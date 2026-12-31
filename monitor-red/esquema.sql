create table equipos(
   id serial primary key,
   nombre varchar(20) not null,
   host varchar(20) not null,
   puerto int not null
);

create table chequeos(
   id serial primary key,
   id_equipo int not null,
   fecha_hora timestamp default current_timestamp,
   estado varchar(5),
   latencia decimal(10,2),
   foreign key (id_equipo) references equipos(id)
);