
pipeline {

    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
        skipDefaultCheckout(true)
    }

    parameters {
        choice(
            name: 'ENVIRONMENT',
            choices: ['qa', 'uat'],
            description: 'Select execution environment'
        )

        string(
            name: 'WORKERS',
            defaultValue: '4',
            description: 'Number of parallel workers'
        )
    }

    stages {

        stage('Checkout') {
            steps {
                cleanWs()
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                echo 'Checking Python installation'

                bat '"C:\\Python314\\python.exe" --version'

                echo 'Installing project dependencies'

                bat '"C:\\Python314\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Run API Tests') {
            steps {
                script {
                    if (!(params.WORKERS ==~ /^[1-9][0-9]*$/)) {
                        error('WORKERS must be a positive integer')
                    }
                }

                echo "Environment: ${params.ENVIRONMENT}"
                echo "Parallel Workers: ${params.WORKERS}"

                withEnv(["ENV=${params.ENVIRONMENT}"]) {
                    bat '"C:\\Python314\\python.exe" -m pytest -n %WORKERS%'
                }
            }
        }
    }

    post {
        always {
            echo 'Publishing HTML Test Report'

            publishHTML(target: [
                allowMissing: true,
                alwaysLinkToLastBuild: true,
                keepAll: true,
                reportDir: 'reports',
                reportFiles: 'report.html',
                reportName: 'Pytest HTML Report'
            ])

            echo 'Publishing Allure Report'

            allure([
                includeProperties: false,
                results: [[
                    path: 'results/allure-results'
                ]]
            ])
        }

        success {
            echo 'API Automation Execution PASSED'
        }

        failure {
            echo 'API Automation Execution FAILED'
        }

        cleanup {
            echo 'Jenkins Pipeline Execution Completed'
        }
    }
}
