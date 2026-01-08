from flask import Flask, render_template, request, redirect, url_for, flash
from Myclass import Solution
app=Flask(__name__)#le décorateur
app.secret_key = "ma_clef_secrete_123"
sol =Solution()
taches=sol.DictTache

@app.route('/')
def home():
    
    
    return render_template('hello.html', taches=taches)

@app.route('/Ajouter', methods=['POST', 'GET'])
def Ajouter():
    message = None

    if request.method == 'POST':
        tache = request.form.get("tacheAjouter")
        sol.AjouterTache(tache, taches)

        flash("✅ La tâche a été ajoutée avec succès !", "success")
        return redirect(url_for('home'))
    
@app.route('/Terminer', methods=['POST'])
def Terminer():
    cle = request.form.get("tacheTermine")
    sol.MarquerTache(cle,sol.DictTache)
    flash("✅ La tâche a été marquée terminée avec succès !", "success")
    return redirect(url_for('home'))
    
@app.route('/Supprimer', methods=['POST'])
def Supprimer():
    cle = request.form.get("tacheSupprime")
    sol.SupprimerTache(cle,sol.DictTache)
    flash("❌ La tâche a été supprimée !", "danger")
    return redirect(url_for('home'))





        
    


if __name__=='__main__':
    app.run(debug=True)