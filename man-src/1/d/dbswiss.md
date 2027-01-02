---
title: "dbSwiss(1)"
name: "dbswiss"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbswiss/"
description: "dbSwiss – create DBM version of Swiss-Prot data"
---

<p>dbSwiss – create DBM version of Swiss-Prot data</p> <h2>SYNOPSIS</h2>
<p>/usr/share/librg-utils-perl/dbSwiss [OPTIONS]</p><p>/usr/share/librg-utils-perl/dbSwiss --datadir /data/swissprot --infile /data/swissprot/uniprot_sprot.dat</p><p>/usr/share/librg-utils-perl/dbSwiss [--help] [--man]</p><h2>DESCRIPTION</h2>
<p>dbSwiss creates DBM version of Swiss-Prot data. This procedure is to replace splitSwiss.pl. splitSwiss.pl saves Swiss-Prot records in separate files resulting in over 13 million relatively tiny files that take very long to create and rsync. dbSwiss instead saves each record into a DBM database that is optimized for fast retrieval.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d, --datadir=<i>path</i></dt> 
<dd>directory of database files, default: '/mnt/project/rost_db/data/swissprot'</dd> 
<dt>--debug</dt> 
 
<dt>--nodebug</dt> 
 
<dt>--first20</dt> 
 
<dt>--nofirst20</dt> 
<dd>process only first 20 records, for debugging</dd> 
<dt>--help</dt> 
 
<dt>-i, --infile=<i>path</i></dt> 
<dd>Swiss-Prot data flatfile, default: '/mnt/project/rost_db/data/swissprot/uniprot_sprot.dat'.</dd> 
<dt>--man</dt> 
 
<dt>--quiet</dt> 
 
<dt>--noquiet</dt> 
<dd>do not print progress status</dd> 
<dt>--readback</dt> 
 
<dt>--noreadback</dt> 
<dd>read records back after storing and print them</dd> 
<dt>--table</dt> 
<dd>name of database table and consequently the base name of database files, default: 'dbswiss'</dd> 
<dt>--version</dt> 
 
<dt>-w, --workdir=<i>path</i></dt> 
<dd>Optional working directory. Automatically created and removed if not defined.</dd>
</dl> <h2>AUTHOR</h2>
<p>Laszlo Kajan &lt;lkajan@rostlab.org&gt;</p>
