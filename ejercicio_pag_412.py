{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyOG4CqZDLnP/a4XgTGuqFNk",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/majo20quintero/Actividad.4.individual-POO/blob/main/ejercicio_pag_412.ipynb\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 2,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "gw8C2rkk2dlr",
        "outputId": "abedac04-1571-42e0-fe78-57f4611b5436"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Valor numérico = g\n",
            "El valor debe ser numérico.\n"
          ]
        }
      ],
      "source": [
        "import math\n",
        "\n",
        "\n",
        "class CalculosNumericos:\n",
        "\n",
        "    @staticmethod\n",
        "    def calcularLogaritmoNeperiano(valor):\n",
        "        try:\n",
        "            # Se verifica que el valor sea positivo\n",
        "            if valor < 0:\n",
        "                raise ArithmeticError(\"El valor debe ser un número positivo\")\n",
        "\n",
        "            # Se calcula el logaritmo neperiano\n",
        "            resultado = math.log(valor)\n",
        "\n",
        "            # Se imprime el resultado obtenido\n",
        "            print(\"Resultado =\", resultado)\n",
        "\n",
        "        except ArithmeticError:\n",
        "            # Se informa que el valor debe ser positivo\n",
        "            print(\"El valor debe ser un número positivo para calcular el logaritmo\")\n",
        "\n",
        "        except ValueError:\n",
        "            # Se informa que el valor debe ser numérico\n",
        "            print(\"El valor debe ser numérico para calcular el logaritmo\")\n",
        "\n",
        "    @staticmethod\n",
        "    def calcularRaizCuadrada(valor):\n",
        "        try:\n",
        "            # Se verifica que el valor sea positivo\n",
        "            if valor < 0:\n",
        "                raise ArithmeticError(\"El valor debe ser un número positivo\")\n",
        "\n",
        "            # Se calcula la raíz cuadrada\n",
        "            resultado = math.sqrt(valor)\n",
        "\n",
        "            # Se imprime el resultado obtenido\n",
        "            print(\"Resultado =\", resultado)\n",
        "\n",
        "        except ArithmeticError:\n",
        "            # Se informa que el valor debe ser positivo\n",
        "            print(\"El valor debe ser un número positivo para calcular la raíz cuadrada\")\n",
        "\n",
        "        except ValueError:\n",
        "            # Se informa que el valor debe ser numérico\n",
        "            print(\"El valor debe ser numérico para calcular la raíz cuadrada\")\n",
        "\n",
        "\n",
        "if __name__ == \"__main__\":\n",
        "\n",
        "    print(\"Valor numérico = \", end=\"\")\n",
        "\n",
        "    try:\n",
        "        # Se lee el valor ingresado\n",
        "        valor = float(input())\n",
        "\n",
        "        # Se calcula el logaritmo neperiano\n",
        "        CalculosNumericos.calcularLogaritmoNeperiano(valor)\n",
        "\n",
        "        # Se calcula la raíz cuadrada\n",
        "        CalculosNumericos.calcularRaizCuadrada(valor)\n",
        "\n",
        "    except ValueError:\n",
        "        # Se informa que el valor ingresado no es numérico\n",
        "        print(\"El valor debe ser numérico.\")"
      ]
    }
  ]
}
