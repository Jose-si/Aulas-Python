create table funcionarios(
	matricula int auto_increment,
    nome varchar (100),
    sobrenome varchar (100),
    cpf varchar (20),
    endereco varchar (100),
    cidade varchar (100),
    salario float,
    primary key (matricula)
    
);
 
create table departamentos(
		codigo int auto_increment,
        nome varchar (100),
        localizacao varchar (100),
        nome_gerente varchar (100),
        primary key (codigo)
        
);

insert into funcionarios (nome,sobrenome,cpf,endereco,cidade,salario)
values ('Funcionario 1','Artur',106,'XXX','Campina Grande',3000);

insert into Funcionarios (nome,sobrenome,cpf,endereco,cidade,salario)
values('Funcionario 2','João','256','XXX','Campina Grande',2000);

insert into Funcionarios (nome,sobrenome,cpf,endereco,cidade,salario)
values ('Funcionario 3','Felipe','412','XXX','Campina Grande',5000);

insert into Funcionarios (nome,sobrenome,cpf,endereco,cidade,salario)
values('Funcionario 4','Milena','055','XXX','Campina Grande',10000);

select nome, sobrenome from funcionarios order by sobrenome desc;
select nome, sobrenome, salario from Funcionarios order by salario desc;
select * from Funcionarios order by cidade;
select * from Funcionarios where salario > 1000;