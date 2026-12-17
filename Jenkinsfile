// Jenkinsfile: Playwright E2E project for Demoblaze. Stages: Setup, E2E Playwright.
// Agent requirements: Python 3.10+ with venv, internet access, and the OS libraries for Chromium
// installed once as root (playwright install-deps chromium); the pipeline runs as a non-root user.
// Jenkins credential required: 'demoblaze-test-account' (Username with password).

pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 20, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '20'))
    }

    environment {
        HEADLESS = 'true'
        BASE_URL = 'https://www.demoblaze.com/index.html'
        TIMEOUT_SECONDS = '10'
        VENV = '.venv'
    }

    stages {
        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv ${VENV}
                    . ${VENV}/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    # Downloads only the browser (no root needed). The OS libraries Chromium needs
                    # are installed once on the agent as root: see README, "CI con Jenkins".
                    playwright install chromium
                '''
            }
        }

        stage('E2E Playwright') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'demoblaze-test-account',
                                                  usernameVariable: 'DEMOBLAZE_USER',
                                                  passwordVariable: 'DEMOBLAZE_PASSWORD')]) {
                    sh '''
                        . ${VENV}/bin/activate
                        behave --junit --junit-directory reports/junit
                    '''
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/junit/**/*.xml'
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
        }
    }
}
