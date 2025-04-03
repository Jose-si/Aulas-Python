create table alunoss (
	matriculaa int auto_increment,
    nome varchar(100),
    endereco varchar(150),
    cidade varchar(100),
    primary key (matriculaa)
);

create table professores (
	codigo int auto_increment,
    nome varchar(100),
    endereco varchar(150),
    cidade varchar(100),
    primary key (codigo)
);

create table disciplinas (
	codigo int auto_increment,
    nome varchar(100),
    carga_h int,
    primary key (codigo)
    
);

insert into alunoss (nome,endereco,cidade) values
('João','Rua ABC','Campina Grande');
insert into alunoss (nome,endereco,cidade) values
('Maria','Rua ABC','Campina Grande');
insert into alunoss (nome,endereco,cidade) values
('José','Rua ABC','João Pessoa');


insert into professores (nome,endereco,cidade) values
('Professor 1','Rua ABC','Campina Grande');
insert into professores (nome,endereco,cidade) values
('Professor 2','Rua ABC','Campina Grande');
insert into professores (nome,endereco,cidade) values
('Professor 3','Rua ABC','Sousa');


insert into disciplinas (nome,carga_h) values
('Python',120);
insert into disciplinas (nome,carga_h) values
('Java 1',60);
insert into disciplinas(nome,carga_h) values
('Java 2',120);


select * from alunoss;
select * from professores;
select * from disciplinas;

select * from professores where cidade = 'Campina grande';
select * from alunoss where cidade = 'Campina Grande';
select * from alunoss where cidade like 'C%G%';

select * from alunoss where matriculaa = 1;
select nome from alunoss where matriculaa = 1;

select * from disciplinas where carga_h >= 120;
select * from disciplinas where nome like '%Python%';
