USE UDEMYTEST1
GO

CREATE OR ALTER PROCEDURE sp_crear_estudiante
    @NombreEstudiante NVARCHAR(100),
    @ApellidoEstudiante NVARCHAR(100),
    @Email NVARCHAR(255),
    @Telefono NVARCHAR(20)
AS
BEGIN
    INSERT INTO Estudiantes (NombreEstudiante, ApellidoEstudiante, Email, Telefono)
    VALUES (@NombreEstudiante, @ApellidoEstudiante, @Email, @Telefono);
END
GO


CREATE OR ALTER PROCEDURE sp_consultar_estudiantes
AS
BEGIN
    SELECT IDEstudiante, NombreEstudiante, ApellidoEstudiante, Email, Telefono
    FROM Estudiantes;
END
GO


CREATE OR ALTER PROCEDURE sp_actualizar_estudiante
    @IDEstudiante INT,
    @NombreEstudiante NVARCHAR(100),
    @ApellidoEstudiante NVARCHAR(100),
    @Email NVARCHAR(255),
    @Telefono NVARCHAR(20)
AS
BEGIN
    UPDATE Estudiantes
    SET NombreEstudiante = @NombreEstudiante,
        ApellidoEstudiante = @ApellidoEstudiante,
        Email = @Email,
        Telefono = @Telefono
    WHERE IDEstudiante = @IDEstudiante;
END
GO


CREATE OR ALTER PROCEDURE sp_eliminar_estudiante
    @IDEstudiante INT
AS
BEGIN
    DELETE FROM Estudiantes
    WHERE IDEstudiante = @IDEstudiante;
END
GO


GRANT EXECUTE ON SCHEMA::dbo TO pythonconsultor;
