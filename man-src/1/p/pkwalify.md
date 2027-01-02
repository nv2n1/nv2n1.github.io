---
title: "pkwalify(1)"
name: "pkwalify"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkwalify/"
description: "pkwalify – Kwalify schema for data structures"
---

<p>pkwalify – Kwalify schema for data structures</p> <h2>SYNOPSIS</h2>
<pre><code>    pkwalify [-v] [-s] [-m parse-mod] -f schemafile datafile</code></pre><h2>DESCRIPTION</h2>
<p><b>pkwalify</b> validates the data from <i>datafile</i> (which may be a YAML or JSON file) against a schema defined with <i>schemafile</i> (which also may be a YAML or JSON file).</p>
<p>It is required that either YAML, YAML::XS or YAML::Syck is installed to parse YAML files, or either JSON or JSON::XS for JSON files. Or the module specified on the command-line.</p>
<p>The program returns the number of errors found in the datafile. An exit status 0 means no errors.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-f <i>schemafile</i></dt> 
<dd>Specify a schema file, either as YAML or JSON. Required.</dd> 
<dt>-m <i>parse-mod</i></dt> 
<dd>Specify the YAML or JSON Perl module to use. Valid modules are: YAML, YAML::XS, YAML::Syck, JSON and JSON::XS.</dd> 
<dt>-s</dt> 
<dd>Be silent if the document is valid.</dd> 
<dt>-v</dt> 
<dd>Show script and module versions and exit.</dd> 
<dt>-h --help</dt> 
<dd>Show summary of options.</dd>
</dl> <h2>AUTHOR</h2>
<p>Slaven Rezić, &lt;srezic@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Kwalify, <b>kwalify</b>(1), JSON, JSON::XS, YAML, YAML::XS, YAML::Syck.</p>
