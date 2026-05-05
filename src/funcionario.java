package model;

public class funcionario extends pessoa {

    private double salario;

    public funcionario(String nome, String cpf, double salario) {
        super(nome, cpf);
        this.salario = salario;
    }

    public double getSalario() {
        return salario;
    }
}