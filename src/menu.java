package view;

import javax.swing.*;
import java.util.ArrayList;
import model.*;

public class menu {

    static ArrayList<cliente> clientes = new ArrayList<>();
    static ArrayList<veiculo> veiculos = new ArrayList<>();

    public static void main(String[] args) {

        while (true) {
            String op = JOptionPane.showInputDialog(
                    "1 - cadastrar cliente\n" +
                            "2 - listar clientes\n" +
                            "3 - cadastrar veiculo\n" +
                            "4 - listar veiculos\n" +
                            "0 - sair"
            );

            if (op == null || op.equals("0")) break;

            switch (op) {
                case "1":
                    cadastrarCliente();
                    break;
                case "2":
                    listarClientes();
                    break;
                case "3":
                    cadastrarVeiculo();
                    break;
                case "4":
                    listarVeiculos();
                    break;
                default:
                    JOptionPane.showMessageDialog(null, "opcao invalida!");
            }
        }
    }

    static void cadastrarCliente() {
        String nome = JOptionPane.showInputDialog("nome:");
        String cpf = JOptionPane.showInputDialog("cpf:");

        clientes.add(new cliente(nome, cpf));

        JOptionPane.showMessageDialog(null, "cliente cadastrado!");
    }

    static void listarClientes() {
        if (clientes.isEmpty()) {
            JOptionPane.showMessageDialog(null, "nenhum cliente cadastrado.");
            return;
        }

        String lista = "";
        for (cliente c : clientes) {
            lista += c.getNome() + " - " + c.getCpf() + "\n";
        }

        JOptionPane.showMessageDialog(null, lista);
    }

    static void cadastrarVeiculo() {
        String modelo = JOptionPane.showInputDialog("modelo:");
        String placa = JOptionPane.showInputDialog("placa:");
        double valor = Double.parseDouble(
                JOptionPane.showInputDialog("valor da diaria:")
        );

        veiculos.add(new veiculo(modelo, placa, valor));

        JOptionPane.showMessageDialog(null, "veiculo cadastrado!");
    }

    static void listarVeiculos() {
        if (veiculos.isEmpty()) {
            JOptionPane.showMessageDialog(null, "nenhum veiculo cadastrado.");
            return;
        }

        String lista = "";
        for (veiculo v : veiculos) {
            lista += v.getModelo() + " - " + v.getPlaca() + "\n";
        }

        JOptionPane.showMessageDialog(null, lista);
    }
}