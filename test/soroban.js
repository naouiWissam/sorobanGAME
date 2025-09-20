class Soroban {
    constructor() {
        this.rods = 9;
        this.upperBeads = [];
        this.lowerBeads = [];
        this.currentValue = 0;
        this.exerciseMode = false;
        this.exerciseResult = 0;
        this.init();
    }

    init() {
        this.createSoroban();
        this.updateDisplay();
    }

    createSoroban() {
        const sorobanDiv = document.getElementById('soroban');
        sorobanDiv.innerHTML = '';

        for (let i = 0; i < this.rods; i++) {
            const rodDiv = document.createElement('div');
            rodDiv.className = 'rod';
            
            // Bille supérieure (valeur 5)
            const upperBead = document.createElement('div');
            upperBead.className = 'bead upper-bead inactive';
            upperBead.onclick = () => this.toggleBead(i, 'upper');
            this.upperBeads[i] = {active: false, element: upperBead};
            rodDiv.appendChild(upperBead);

            // Barre centrale
            const bar = document.createElement('div');
            bar.style.width = '80%';
            bar.style.height = '3px';
            bar.style.backgroundColor = '#000';
            bar.style.margin = '10px 0';
            rodDiv.appendChild(bar);

            // Billes inférieures (4 billes, valeur 1 chacune)
            for (let j = 0; j < 4; j++) {
                const lowerBead = document.createElement('div');
                lowerBead.className = 'bead lower-bead inactive';
                lowerBead.onclick = () => this.toggleBead(i, 'lower', j);
                if (!this.lowerBeads[i]) this.lowerBeads[i] = [];
                this.lowerBeads[i][j] = {active: false, element: lowerBead};
                rodDiv.appendChild(lowerBead);
            }

            sorobanDiv.appendChild(rodDiv);
        }
    }

    toggleBead(rodIndex, type, beadIndex = 0) {
        if (type === 'upper') {
            this.upperBeads[rodIndex].active = !this.upperBeads[rodIndex].active;
            this.upperBeads[rodIndex].element.className = 
                this.upperBeads[rodIndex].active ? 'bead upper-bead' : 'bead upper-bead inactive';
        } else {
            this.lowerBeads[rodIndex][beadIndex].active = !this.lowerBeads[rodIndex][beadIndex].active;
            this.lowerBeads[rodIndex][beadIndex].element.className = 
                this.lowerBeads[rodIndex][beadIndex].active ? 'bead lower-bead' : 'bead lower-bead inactive';
        }
        this.calculateValue();
    }

    calculateValue() {
        let total = 0;
        for (let i = 0; i < this.rods; i++) {
            let rodValue = 0;
            
            if (this.upperBeads[i].active) {
                rodValue += 5;
            }
            
            for (let j = 0; j < 4; j++) {
                if (this.lowerBeads[i][j].active) {
                    rodValue += 1;
                }
            }
            
            const positionValue = Math.pow(10, this.rods - i - 1);
            total += rodValue * positionValue;
        }
        
        this.currentValue = total;
        this.updateDisplay();
    }

    updateDisplay() {
        document.getElementById('value').textContent = this.currentValue.toLocaleString();
    }

    generateExercise() {
        const operations = ['+', '-', '×'];
        const operation = operations[Math.floor(Math.random() * operations.length)];
        
        let a, b;
        switch(operation) {
            case '+':
                a = Math.floor(Math.random() * 50) + 1;
                b = Math.floor(Math.random() * 50) + 1;
                this.exerciseResult = a + b;
                break;
            case '-':
                a = Math.floor(Math.random() * 100) + 10;
                b = Math.floor(Math.random() * a) + 1;
                this.exerciseResult = a - b;
                break;
            case '×':
                a = Math.floor(Math.random() * 10) + 1;
                b = Math.floor(Math.random() * 10) + 1;
                this.exerciseResult = a * b;
                break;
        }
        
        this.exerciseMode = true;
        document.getElementById('exercise').textContent = `${a} ${operation} ${b} = ?`;
        document.getElementById('feedback').textContent = '';
        this.reset();
    }

    reset() {
        this.upperBeads.forEach(bead => {
            bead.active = false;
            bead.element.className = 'bead upper-bead inactive';
        });
        this.lowerBeads.forEach(rod => {
            rod.forEach(bead => {
                bead.active = false;
                bead.element.className = 'bead lower-bead inactive';
            });
        });
        this.calculateValue();
    }

    validateAnswer() {
        if (!this.exerciseMode) {
            document.getElementById('feedback').textContent = "Cliquez d'abord sur 'M'exercer'";
            document.getElementById('feedback').style.color = 'red';
            return;
        }

        if (this.currentValue === this.exerciseResult) {
            document.getElementById('feedback').textContent = 'Bravo! Réponse correcte!';
            document.getElementById('feedback').style.color = 'green';
        } else {
            document.getElementById('feedback').textContent = `Faux! La réponse était: ${this.exerciseResult}`;
            document.getElementById('feedback').style.color = 'red';
        }
    }
}

// Initialisation
const soroban = new Soroban();

function generateExercise() {
    soroban.generateExercise();
}

function validateAnswer() {
    soroban.validateAnswer();
}