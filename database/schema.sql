CREATE TABLE roles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE
);


CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    correo TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    rol_id INTEGER,

    FOREIGN KEY (rol_id) REFERENCES roles(id)
);


CREATE TABLE pacientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    cedula TEXT NOT NULL UNIQUE,
    telefono TEXT,
    direccion TEXT,
    fecha_nacimiento TEXT,
    aseguradora TEXT
);


CREATE TABLE especialidades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE
);


CREATE TABLE medicos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    especialidad_id INTEGER,

    FOREIGN KEY (especialidad_id)
    REFERENCES especialidades(id)
);


CREATE TABLE citas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    paciente_id INTEGER,
    medico_id INTEGER,
    fecha TEXT NOT NULL,
    hora TEXT NOT NULL,
    estado TEXT DEFAULT 'Programada',

    FOREIGN KEY (paciente_id)
    REFERENCES pacientes(id),

    FOREIGN KEY (medico_id)
    REFERENCES medicos(id)
);


CREATE TABLE medicamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    descripcion TEXT,
    stock INTEGER DEFAULT 0,
    fecha_vencimiento TEXT
);


CREATE TABLE movimientos_inventario (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicamento_id INTEGER,
    tipo TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    fecha TEXT,

    FOREIGN KEY (medicamento_id)
    REFERENCES medicamentos(id)
);


CREATE TABLE facturas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    paciente_id INTEGER,
    fecha TEXT,
    total REAL,

    FOREIGN KEY (paciente_id)
    REFERENCES pacientes(id)
);


CREATE TABLE pagos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    factura_id INTEGER,
    metodo_pago TEXT,
    monto REAL,
    fecha TEXT,

    FOREIGN KEY (factura_id)
    REFERENCES facturas(id)
);