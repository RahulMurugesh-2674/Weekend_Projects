pipeline {
    agent any
    stages{
        stage('Install Dependencies'){
            steps{
                bat 'python -m pip install -r requirement.txt'
            }
        }
        stage('Run Tests'){
            steps{
                bat 'python -m pytest --junitxml=reports/bms-test-results.xml'
            }
        }
    }
    post{
        always{
            junit 'reports/bms-test-results.xml'
        }
    }
}