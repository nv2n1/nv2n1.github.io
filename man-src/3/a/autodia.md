---
title: "Autodia(3)"
name: "autodia"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia/"
description: "Autodia.pm – The configuration and Utility perl module for AutoDia."
---

<p>Autodia.pm – The configuration and Utility perl module for AutoDia.</p> <h2>VERSION</h2>
<p>2.14</p> <h2>DESCRIPTION</h2>
<p>AutoDia takes source files as input and using a handler parses them to create documentation through templates. The handlers allow AutoDia to parse any language by providing a handler and registering in in autodia.pm. The templates allow the output to be heavily customised from Dia XML to simple HTML and separates the logic of the application from the presentation of the results.</p>
<p>AutoDia is written in perl and defaults to the perl handler and file extension matching unless a language is specified using the -l switch.</p>
<p>AutoDia requires Template Toolkit and Perl 5. Some handlers and templates may require additional software.</p>
<p>Helpful information, links and news can be found at the autodia website - http://www.aarontrevena.co.uk/opensource/autodia/</p> <h2>METHODS</h2>
<dl> 
<dt>getHandlers =item getPattern =item setConfig</dt> 

</dl> <h2>Configuring AutoDia via Autodia.pm</h2>
<p>To add handlers or languages edit this file.</p>
<dl> 
<dt>To add a handler/parser</dt> 
<dd>Add the language or name of the parser and the name of the module to the %handlers hash in the getHandlers function. <p>for example :</p> <p>&quot;perl&quot; =&gt; 'HandlerPerl',</p> <p>Documentation on writing your own handler can be found in the HandlerPerl and Handler perl modules</p> </dd> 
<dt>To add a new language or file extension or file matching patter</dt> 
<dd>Add the name of the pattern and a hashreference to its properties to %patterns in the get_patterns function. <p>for example :</p> <p>&quot;perl&quot; =&gt; \%perl,</p> <p>Create a hash of its properties that will be pointed to by the above hashref</p> <p>for example :</p> <p>my %perl = ( <br/> regex =&gt; '\w+\.p[ml]$', <br/> wildcards =&gt; [ <br/> &quot;pl&quot;, &quot;pm&quot;, <br/> ], <br/> );</p> </dd>
</dl> <h2>USAGE</h2>
<p>use the autodia script to run autodia.</p>
<dl> 
<dt>autodia ([-i filename [-p path] ] or [-d directory [-r] ]) [options]</dt> 
 
<dt>autodia -i filename : use filename as input</dt> 
 
<dt>autodia -i 'filea fileb filec' : use filea, fileb and filec as input</dt> 
 
<dt>autodia -i filename -p .. : use ../filename as input file</dt> 
 
<dt>autodia -d directoryname : use *.pl/pm in directoryname as input files</dt> 
 
<dt>autodia -d 'foo bar quz' : use *pl/pm in directories foo, bar and quz as input files</dt> 
 
<dt>autodia -d directory -r : use *pl/pm in directory and its subdirectories as input files</dt> 
 
<dt>autodia -o outfile.xml : use outfile.xml as output file (otherwise uses autodial.out.xml)</dt> 
 
<dt>autodia -m [file|directory] : use multiple output files split by file or directory (creates an autodia-files directory containing files)</dt> 
 
<dt>autodia -O : output to stdout</dt> 
 
<dt>autodia -l language : parse source as language (ie: C) and look for appropriate filename extensions if also -d</dt> 
 
<dt>autodia -t templatefile : use templatefile as template (otherwise uses template.xml)</dt> 
 
<dt>autodia -S : silent mode, no output to stdout except with -O</dt> 
 
<dt>autodia -h : display this help message</dt> 

</dl> <h2>AUTHOR</h2>
<p>Aaron Trevena, &lt;aaron.trevena@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2001 - 2007 by Aaron Trevena</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
