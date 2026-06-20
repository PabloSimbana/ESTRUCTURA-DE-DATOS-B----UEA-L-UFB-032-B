using System;
using System.Collections.Generic;

namespace AgendaTelefonicaApp
{
    // Registro: Clase que representa el objeto de datos
    public class Contacto
    {
        public string Nombre { get; set; }
        public string Telefono { get; set; }

        public Contacto(string nombre, string telefono)
        {
            Nombre = nombre;
            Telefono = telefono;
        }

        public override string ToString() => $"Nombre: {Nombre.PadRight(15)} | Teléfono: {Telefono}";
    }

    public class Agenda
    {
        // Estructura: Lista (vector dinámico) para almacenar los contactos
        private List<Contacto> contactos = new List<Contacto>();

        public void AgregarContacto(string nombre, string telefono)
        {
            contactos.Add(new Contacto(nombre, telefono));
            Console.WriteLine("Contacto guardado exitosamente.");
        }

        public void ListarContactos()
        {
            Console.WriteLine("\n--- Reporte de Agenda ---");
            if (contactos.Count == 0) Console.WriteLine("La agenda está vacía.");
            foreach (var c in contactos) Console.WriteLine(c.ToString());
        }

        public void ConsultarPorNombre(string nombre)
        {
            var encontrado = contactos.Find(c => c.Nombre.Equals(nombre, StringComparison.OrdinalIgnoreCase));
            Console.WriteLine(encontrado != null ? encontrado.ToString() : "Contacto no encontrado.");
        }
    }

    class Program
    {
        static void Main(string[] args)
        {
            Agenda miAgenda = new Agenda();
            // Simulación de datos precargados
            miAgenda.AgregarContacto("Juan Perez", "0998877665");
            miAgenda.AgregarContacto("Ana Gomez", "0987654321");
            
            miAgenda.ListarContactos();
            Console.WriteLine("\nConsultando a 'Juan Perez':");
            miAgenda.ConsultarPorNombre("Juan Perez");
        }
    }
}
