---
title: "stag-autoddl(1)"
name: "stag-autoddl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-autoddl/"
description: "stag-autoddl.pl – wrapper for the Data::Stag modules"
---

<p>stag-autoddl.pl – wrapper for the Data::Stag modules</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-autoddl.pl -parser XMLAutoddl -handler ITextWriter file1.txt file2.txt
  stag-autoddl.pl -parser MyMod::MyParser -handler MyMod::MyWriter file.txt</code></pre><h2>DESCRIPTION</h2>
<p>script wrapper for the Data::Stag modules</p>
<dl> 
<dt>-help|h</dt> 
<dd>shows this document</dd> 
<dt>-p|parser FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>xml assumed as default</p> </dd> 
<dt>-w|writer FORMAT</dt> 
<dd>FORMAT is one of xml, sxpr or itext, or the name of a perl module <p>This is only used if transforms are required on the data to turn it into relational form; the transformed xml (or other stag format) is stored in the file specified by -t</p> </dd> 
<dt>-link|l NODE_NAME</dt> 
<dd>this node name will be used as a linking table <p>multiple linking nodes can be set:</p>  <pre> -l foo2bar -l x2y -l bim2bum
    </pre> </dd> 
<dt>-t TRANSFORMED_FILE_NAME</dt> 
<dd>the transformed input file is written here</dd>
</dl>
