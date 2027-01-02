---
title: "autodia(1)"
name: "autodia"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autodia/"
description: "autodia – a perl script using the Autodia modules to create UML Class Diagrams or documents. from code or other data sources."
---

<p>autodia – a perl script using the Autodia modules to create UML Class Diagrams or documents. from code or other data sources.</p> <h2>INTRODUCTION</h2>
<p>AutoDia takes source files as input and using a handler parses them to create documentation through templates. The handlers allow AutoDia to parse any language by providing a handler and registering in in autodia.pm. The templates allow the output to be heavily customised from Dia XML to simple HTML and separates the logic of the application from the presentation of the results.</p>
<p>AutoDia is written in perl and defaults to the perl handler and file extension matching unless a language is specified using the -l switch.</p>
<p>AutoDia requires Template Toolkit and Perl 5. Some handlers and templates may require additional software, for example the Java SDK for the java handler.</p>
<p>AutoDia can use GraphViz to generate layout coordinates, and can produce di-graphs (notation for directional graphs) in dot (plain or canonical) and vcg, as well as Dia xml.</p>
<p>Helpful information, links and news can be found at the autodia website - http://www.aarontrevena.co.uk/opensource/autodia/</p> <h2>USAGE</h2>
<dl> 
<dt>&quot;autodia ([-i filename [-p path] ] or [-d directory [-r] ]) [options]&quot;</dt> 
 
<dt>&quot;autodia -i filename : use filename as input&quot;</dt> 
 
<dt>&quot;autodia -i 'filea fileb filec' : use filea, fileb and filec as input&quot;</dt> 
 
<dt>&quot;autodia -i filename -p .. : use ../filename as input file&quot;</dt> 
 
<dt>&quot;autodia -d directoryname : use *.pl/pm in directoryname as input files&quot;</dt> 
 
<dt>&quot;autodia -d 'foo bar quz' : use *pl/pm in directories foo, bar and quz as input files&quot;</dt> 
 
<dt>&quot;autodia -d directory -r : use *pl/pm in directory and its subdirectories as input files&quot;</dt> 
 
<dt>&quot;autodia -d directory -F : use files in directory but only one file per diagram&quot; =item &quot;autodia.pl -d directory -C : use files in directory but skip CVS directories&quot;</dt> 
 
<dt>&quot;autodia -o outfile.xml : use outfile.xml as output file (otherwise uses autodial.out.dia)&quot;</dt> 
 
<dt>&quot;autodia -O : output to stdout&quot;</dt> 
 
<dt>&quot;autodia -l language : parse source as language (ie: C) and look for appropriate filename extensions if also -d&quot;</dt> 
 
<dt>&quot;autodia -t templatefile : use templatefile as template (otherwise uses template.xml)&quot;</dt> 
 
<dt>&quot;autodia -l DBI -i &quot;mysql:test:localhost&quot; -U username -P password : use test database on localhost with username and password as username and password&quot;</dt> 
 
<dt>&quot;autodia -l Mason -i &quot;/index.html&quot; -p comp_root -G '\$c' : use HTML::Mason to fetch /index.html from comp_root and show all components in reach. -G corresponds to allow_globals.&quot;</dt> 
 
<dt>&quot;autodia -z : output via graphviz&quot;</dt> 
 
<dt>&quot;autodia -Z : output via springgraph&quot;</dt> 
 
<dt>&quot;autodia -v : output via VCG &quot;</dt> 
 
<dt>&quot;autodia -s skipfile : exclude files or packagenames matching those listed in file&quot;</dt> 
 
<dt>c&lt;autodia -D : ignore dependencies (ie do not process or display dependencies)&gt;</dt> 
 
<dt>&quot;autodia -K : do not display packages that are not part of input&quot;</dt> 
 
<dt>&quot;autodia -k : do not display superclasses that are not part of input&quot;</dt> 
 
<dt>&quot;autodia -H : show only Public/Visible methods&quot;</dt> 
 
<dt>&quot;autodia -m : show only Class methods&quot;</dt> 
 
<dt>&quot;autodia -M : do not show Class Methods&quot;</dt> 
 
<dt>&quot;autodia -a : show only Class Attributes&quot;</dt> 
 
<dt>&quot;autodia -A : do not show Class Attributes&quot;</dt> 
 
<dt>&quot;autodia -S : silent mode, no output to stdout except with -O&quot;</dt> 
 
<dt>&quot;autodia -h : display this help message&quot;</dt> 
 
<dt>&quot;autodia -V : display version and copyright message&quot;</dt> 

</dl>
