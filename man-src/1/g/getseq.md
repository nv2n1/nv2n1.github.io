---
title: "getSeq(1)"
name: "getseq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getseq/"
description: "getSeq – print genome sequences from databases on the standard output"
---

<p>getSeq – print genome sequences from databases on the standard output</p> <h2>SYNOPSIS</h2>
<p>MySQL:</p><p>getSeq [OPTIONS] --species=SPECIES --seq=SEQUENCE --dbaccess=dbname,host,user,passwd</p><p>SQLite:</p><p>getSeq [OPTIONS] --species=SPECIES --seq=SEQUENCE --dbaccess=dbname.db --speciesfilenames=SPECIESFILENAMES</p><h2>DESCRIPTION</h2>
<p>Retrieve a genome sequence from a MySQL and SQLite database or a part of it. Optionally the reverse complement is printed. Print to standard output.</p> <h2>OPTIONS</h2> <h3>Mandatory options</h3>
<p><b>-s</b>, <b>--species</b>=<i>SPECIES</i></p>
<p>SPECIES is the species identifier used when loading the sequence into the database.</p>
<p><b>-q</b>, <b>--seq</b>=<i>SEQUENCE</i></p>
<p>SEQUENCE is the ID of the sequence to retrieve.</p>
<p><b>-c</b>, <b>--dbaccess</b>=<i>database</i></p> <p>MySQL:</p>
<p>a string containing dbname, host, user, passwd joined with a comma</p><p>dbname</p>
<p>the name of the SQL database</p>
<p>host</p>
<p>the host name or IP</p>
<p>user</p>
<p>the database user</p>
<p>passwd</p>
<p>users and password</p> <p>SQLite:</p>
<p>the file name of the SQLite database (must contain a dot)</p> <p><b>-f</b>, <b>--speciesfilenames=SPECIESFILENAMES</b></p>
<p>This parameter is only recognized for SQLite databases.
<br/>
SPECIESFILENAMES is the file where the species identifier and the related file names of the sequences are stored.
<br/>
Format:</p>
 <pre>    Homo sapiens &lt;TAB&gt; /dir/to/genome/human.fa
    Mus musculus &lt;TAB&gt; /dir/to/genome/mouse.fa</pre> <h3>Additional options</h3>
<p><b>-a</b>, <b>--start</b>=<i>number</i></p>
<p>Retrieve subsequence starting at this position (coordinates are 1-based).</p>
<p><b>-b</b>, <b>--end</b>=<i>number</i></p>
<p>Retrieve subsequence ending at this position(coordinates are 1-based).</p>
<p><b>-r</b>, <b>--rc</b></p>
<p>Output the reverse complement of the sequence.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Produce help message.</p> <h2>EXAMPLE</h2> <pre>  MySQL:
    getSeq --species=mouse --seq=chr16 --dbaccess=vertebrates,localhost,myuser,mypasswd
    getSeq --species=human --seq=chr21 --start=32026 --end=32085 --rc --dbaccess=vertebrates,localhost,myuser,mypasswd
  SQLite:
    getSeq --species=mouse --seq=chr16 --dbaccess=vertebrates.db --speciesfilenames=speciesfilenames.tsv</pre> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p>
