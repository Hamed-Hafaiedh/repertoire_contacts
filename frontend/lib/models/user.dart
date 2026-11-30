class User {
  final int? id;
  final String nom;
  final String prenom;
  final String email;
  final String? motDePasse; // Optional for login responses

  User({
    this.id,
    required this.nom,
    required this.prenom,
    required this.email,
    this.motDePasse,
  });

  factory User.fromJson(Map<String, dynamic> map) {
    return User(
      id: map['id'],
      nom: map['nom'],
      prenom: map['prenom'],
      email: map['email'],
      motDePasse: map['mot_de_passe'],
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'nom': nom,
      'prenom': prenom,
      'email': email,
      if (motDePasse != null) 'mot_de_passe': motDePasse,
    };
  }

  Map<String, dynamic> toJsonWithId() {
    return {
      'id': id,
      'nom': nom,
      'prenom': prenom,
      'email': email,
      if (motDePasse != null) 'mot_de_passe': motDePasse,
    };
  }
}


