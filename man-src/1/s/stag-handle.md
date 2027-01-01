---
title: "stag-handle(1)"
name: "stag-handle"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-handle/"
description: "stag-handle – streams a stag file through a handler into a writer"
---

<p>stag-handle – streams a stag file through a handler into a writer</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-handle -w itext -c my-handler.pl myfile.xml &gt; processed.itext
  stag-handle -w itext -p My::Parser -m My::Handler myfile.xml &gt; processed.itext</code></pre><h2>DESCRIPTION</h2>
<p>will take a Stag compatible format (xml, sxpr or itext), turn the data into an event stream passing it through my-handler.pl</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>-help|h</dt> 
<dd>shows this document</dd> 
<dt>-module|m PERLMODULE</dt> 
<dd>A module that is used to transform the input events the module should inherit from Data::Stag::BaseHandler</dd> 
<dt>-unit|u NODE_NAME</dt> 
<dd>(you should always use this option if you specify -m) <p>this is the unit that gets passed to the handler/transformer. this will get set automatically if you use the the -c, -s or -t options</p> <p>multiple units can be set</p>  <pre>  -u foo -u bar -u boz
    </pre> </dd> 
<dt>-writer|w WRITER</dt> 
<dd>writer for final transformed tree; can be xml, sxpr or itext</dd> 
<dt>-module|m MODULE</dt> 
<dd>perl modules for handling events</dd> 
<dt>-codefile|c FILE</dt> 
<dd>a file containing a perlhashref containing event handlers - see below</dd> 
<dt>-sub|s PERL</dt> 
<dd>a perl hashref containing handlers</dd> 
<dt>-trap|t ELEMENT=SUB</dt> 

</dl> <h2>EXAMPLES</h2>
<pre>  unix&gt; cat my-handler.pl
  {
    person =&gt; sub {
        my ($self, $person) = @_;
        $person-&gt;set_fullname($person-&gt;get_firstname . ' ' .
                           $person-&gt;get_lastname);
        $person;
    },
    address =&gt; sub {
        my ($self, $address) = @_;
        # remove addresses altogether from processed file
        return;
    },
  }
</pre>
