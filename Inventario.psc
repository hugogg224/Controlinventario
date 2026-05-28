Algoritmo ControlInventario
	
    Dimension codigo[100]
    Dimension nombre[100]
    Dimension categoria[100]
    Dimension stock[100]
    Dimension precio[100]
	
    Definir codigo, stock Como Entero
    Definir nombre, categoria Como Cadena
    Definir precio Como Real
    Definir n, opcion Como Entero
	
    n <- 0
	
    Repetir
		
        Escribir ""
        Escribir "===== MENU ====="
        Escribir "1. Agregar producto"
        Escribir "2. Buscar producto"
        Escribir "3. Actualizar stock"
        Escribir "4. Vender producto"
        Escribir "5. Mostrar inventario"
        Escribir "6. Salir"
		
        Leer opcion
		
        Segun opcion Hacer
			
            1:
                AgregarProducto(codigo, nombre, categoria, stock, precio, n)
				
            2:
                BuscarProducto(codigo, nombre, categoria, stock, precio, n)
				
            3:
                ActualizarStock(codigo, stock, n)
				
            4:
                VenderProducto(codigo, stock, n)
				
            5:
                MostrarInventario(codigo, nombre, categoria, stock, precio, n)
				
            6:
                Escribir "Saliendo del sistema..."
				
        FinSegun
		
    Hasta Que opcion = 6
	
FinAlgoritmo


// ================= FUNCIONES =================

SubProceso AgregarProducto(codigo Por Referencia, nombre Por Referencia, categoria Por Referencia, stock Por Referencia, precio Por Referencia, n Por Referencia)
	
    Escribir "Codigo:"
    Leer codigo[n]
	
    Escribir "Nombre:"
    Leer nombre[n]
	
    Escribir "Categoria:"
    Leer categoria[n]
	
    Escribir "Stock:"
    Leer stock[n]
	
    Escribir "Precio:"
    Leer precio[n]
	
    n <- n + 1
	
    Escribir "Producto agregado"
	
FinSubProceso


SubProceso BuscarProducto(codigo, nombre, categoria, stock, precio, n)
	
    Definir buscado, i Como Entero
    Definir encontrado Como Logico
	
    encontrado <- Falso
	
    Escribir "Ingrese codigo:"
    Leer buscado
	
    Para i <- 0 Hasta n - 1 Hacer
		
        Si codigo[i] = buscado Entonces
			
            Escribir "Nombre: ", nombre[i]
            Escribir "Categoria: ", categoria[i]
            Escribir "Stock: ", stock[i]
            Escribir "Precio: ", precio[i]
			
            encontrado <- Verdadero
			
        FinSi
		
    FinPara
	
    Si encontrado = Falso Entonces
        Escribir "Producto no encontrado"
    FinSi
	
FinSubProceso


SubProceso ActualizarStock(codigo, stock Por Referencia, n)
	
    Definir buscado, cantidad, i Como Entero
	
    Escribir "Codigo:"
    Leer buscado
	
    Para i <- 0 Hasta n - 1 Hacer
		
        Si codigo[i] = buscado Entonces
			
            Escribir "Cantidad a agregar:"
            Leer cantidad
			
            stock[i] <- stock[i] + cantidad
			
            Escribir "Stock actualizado"
			
        FinSi
		
    FinPara
	
FinSubProceso


SubProceso VenderProducto(codigo, stock Por Referencia, n)
	
    Definir buscado, cantidad, i Como Entero
	
    Escribir "Codigo:"
    Leer buscado
	
    Para i <- 0 Hasta n - 1 Hacer
		
        Si codigo[i] = buscado Entonces
			
            Escribir "Cantidad a vender:"
            Leer cantidad
			
            Si stock[i] >= cantidad Entonces
				
                stock[i] <- stock[i] - cantidad
				
                Escribir "Venta realizada"
				
            SiNo
				
                Escribir "Stock insuficiente"
				
            FinSi
			
        FinSi
		
    FinPara
	
FinSubProceso


SubProceso MostrarInventario(codigo, nombre, categoria, stock, precio, n)
	
    Definir i Como Entero
	
    Si n = 0 Entonces
		
        Escribir "Inventario vacio"
		
    SiNo
		
        Para i <- 0 Hasta n - 1 Hacer
			
            Escribir "Codigo: ", codigo[i]
            Escribir "Nombre: ", nombre[i]
            Escribir "Categoria: ", categoria[i]
            Escribir "Stock: ", stock[i]
            Escribir "Precio: ", precio[i]
            Escribir "----------------------"
			
        FinPara
		
    FinSi
	
FinSubProceso