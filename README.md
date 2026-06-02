# Application d'Assistance Pédagogique (Gestion Q&A Enseignants-Élèves)

## 📌 Présentation
Cette application Python est une plateforme de gestion de questions-réponses conçue pour fluidifier la communication entre les élèves et le corps enseignant. L'application intègre un système robuste de gestion des comptes utilisateurs et applique un cloisonnement strict des données : **chaque enseignant dispose d'un espace sécurisé et ne peut visualiser et répondre qu'aux questions qui lui sont spécifiquement adressées**.

## 🛡️ Fonctionnalités Clés & Sécurité
* **Gestion des Comptes & Authentification :** Inscription, connexion et déconnexion sécurisées des utilisateurs (Élèves et Enseignants).
* **Contrôle d'Accès Clé (Isolation des profils) :** Application stricte du principe de cloisonnement. Un enseignant ne possède aucun droit d'accès ni de visibilité sur les flux de questions d'un autre enseignant.
* **Espace Élève :** Interface permettant de soumettre des questions ciblées à un enseignant spécifique choisi dans la liste des comptes actifs.
* **Espace Enseignant :** Tableau de bord centralisant les questions en attente et permettant d'y répondre directement.

## 🛠️ Technologies Utilisées
* **Langage :** Python 3
* **Gestion de Base de Données :** Base relationnelle (Utilisation de requêtes SQL paramétrées pour prévenir les risques d'injections SQL / OWASP Top 10)
* **Architecture logicielle :** Isolation logique basée sur l'identifiant de session de l'utilisateur connecté.

## 📐 Logique de Cloisonnement (Backend)
L'isolement des données repose sur un filtrage strict au niveau de la persistance. Les requêtes de sélection pour l'interface enseignant intègrent systématiquement l'identifiant unique de la session active afin d'empêcher toute fuite d'information ou élévation de privilèges horizontale :

```sql
SELECT * FROM Questions WHERE Teacher_ID = Current_User_ID;
