---
title: "load2db(1)"
name: "load2db"
section: "1"
letter: "l"
url: "/docs/linux/man/1-load2db/"
description: "load2db – load genome sequences and extrinsic evidence hints into a MySQL database"
---

<p>load2db – load genome sequences and extrinsic evidence hints into a MySQL database</p> <h2>SYNOPSIS</h2>
<pre><code>load2db [OPTIONS] --species=SPECIES --dbaccess=dbname,host,user,passwd inputfilename</code></pre><h2>DESCRIPTION</h2>
<p><b>load2db</b> is a tool to load genome sequences and extrinsic evidence hints into a MySQL database. <br/> This database must be created before calling <b>load2db</b>. <br/> When storing genomes/hints of multiple organisms call this program repeatedly for each one.</p> <h2>OPTIONS</h2>
<p><i>inputfilename</i> refers to a genome file in FASTA format or a hints file in GFF format.</p> <h3>Mandatory options</h3>
<p><b>-s</b>, <b>--species</b>=<i>SPECIES</i></p>
<p>SPECIES is a name for your species and the same identifier as is used in the treefile and alnfile parameters to augustus.</p>
<p><b>-d</b>, <b>--dbaccess</b>=<i>dbname,host,user,passwd</i></p>
<p>dbname,host,user,passwd are the name of the SQL database, the host name or IP, the database user and password</p> <h3>Additional options</h3>
<p><b>-c</b>, <b>--chunksize</b>=<i>size</i> (⇐ 1000000)</p>
<p>This option is only relevant when loading a sequence file.
<br/>
The sequences in the input genome are split into chunks of this size so that subsequent retrievals of small sequence ranges do not require to read the complete - potentially much longer - chromosome. Default Value: 50000</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Produce help message.</p> <h2>EXAMPLE</h2> <pre>  create database before calling load2db:
   $ mysql -u root -p
   &gt; CREATE DATABASE vertebrates;
   &gt; CREATE USER 'myuser'@'%' IDENTIFIED BY 'mypasswd'; /* or whatever the password code is*/
   &gt; GRANT ALL ON vertebrates.* TO 'myuser'@'%' IDENTIFIED BY 'mypasswd';
  load2db --species=mouse --dbaccess=vertebrates,localhost,myuser,mypasswd mouse.fa
  load2db --species=mouse --dbaccess=vertebrates,localhost,myuser,mypasswd mouse.hints.gff
  load2db --species=human --dbaccess=vertebrates,localhost,myuser,mypasswd human.fa
  load2db --species=human --dbaccess=vertebrates,localhost,myuser,mypasswd human.hints.gff</pre> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p>
