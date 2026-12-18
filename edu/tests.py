from django.test import TestCase
from django.urls import reverse

from .models import Matricula


class MatriculaViewTests(TestCase):
    def test_get_exibe_formulario(self):
        response = self.client.get(reverse('matricula'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Faça sua matrícula')

    def test_post_valido_salva_e_redireciona(self):
        response = self.client.post(
            reverse('matricula'), {'nome': 'Ana', 'curso': 'Informática'}
        )
        self.assertRedirects(response, reverse('matricula'))
        self.assertEqual(Matricula.objects.count(), 1)

    def test_post_vazio_mostra_erros_e_nao_salva(self):
        response = self.client.post(reverse('matricula'), {})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)
        self.assertEqual(Matricula.objects.count(), 0)
