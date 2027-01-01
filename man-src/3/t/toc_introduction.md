---
title: "toc_introduction(3)"
name: "toc_introduction"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toc_introduction/"
description: "doctools2toc_introduction – DocTools – Tables of Contents"
---

<p>doctools2toc_introduction – DocTools - Tables of Contents</p> <h2>DESCRIPTION</h2>
<p><i>doctoc</i> (short for <i>documentation tables of contents</i>) stands for a set of related, yet different, entities which are working together for the easy creation and transformation of tables and contents for documentation.</p>
<p>These are</p>
<dl> 
<dt>[1]</dt> 
<dd>A tcl based language for the semantic markup of a table of contents. Markup is represented by Tcl commands. Beginners should start with the <i>doctoc language introduction</i>. The formal specification is split over two documents, one dealing with the <i>doctoc language syntax</i>, the other a <i>doctoc language command reference</i>.</dd> 
<dt>[2]</dt> 
<dd>A set of packages for the programmatic manipulation of tables of contents in memory, and their conversion between various formats, reading and writing. The aforementioned markup language is one of the formats which can be both read from and written to.</dd> 
<dt>[3]</dt> 
<dd>The system for the conversion of tables of contents is based on a plugin mechanism, for this we have two APIs describing the interface between the packages above and the import/export plugins.</dd>
</dl>
<p>Which of the more detailed documents are relevant to the reader of this introduction depends on their role in the documentation process.</p>
<dl> 
<dt>[1]</dt> 
<dd>A <i>writer</i> of documentation has to understand the markup language itself. A beginner to doctoc should read the more informally written <i>doctoc language introduction</i> first. Having digested this the formal <i>doctoc language syntax</i> specification should become understandable. A writer experienced with doctoc may only need the <i>doctoc language command reference</i> from time to time to refresh her memory. <p>While a document is written the <b>dtp</b> application can be used to validate it, and after completion it also performs the conversion into the chosen system of visual markup, be it *roff, HTML, plain text, wiki, etc. The simpler <b>dtplite</b> application makes internal use of doctoc when handling directories of documentation, automatically generating a proper table of contents for them.</p> </dd> 
<dt>[2]</dt> 
<dd>A <i>processor</i> of documentation written in the <i>doctoc</i> markup language has to know which tools are available for use. <p>The main tool is the aforementioned <b>dtp</b> application provided by Tcllib. The simpler <b>dtplite</b> does not expose doctoc to the user. At the bottom level, common to both applications, however we find the three packages providing the basic facilities to handle tables of contents, i.e. import from textual formats, programmatic manipulation in memory, and export to textual formats. These are</p> </dd>
</dl> <dl> 
<dt><b>doctoools::toc</b></dt> 
<dd>Programmatic manipulation of tables of contents in memory.</dd> 
<dt><b>doctoools::toc::import</b></dt> 
<dd>Import of tables of contents from various textual formats. The set of supported formats is extensible through plugin packages.</dd> 
<dt><b>doctoools::toc::export</b></dt> 
<dd>Export of tables of contents to various textual formats. The set of supported formats is extensible through plugin packages.</dd>
</dl> <dl> 
 
<dd>See also section <b>Package Overview</b> for an overview of the dependencies between these and other, supporting packages.</dd> 
<dt>[3]</dt> 
<dd>At last, but not least, <i>plugin writers</i> have to understand the interaction between the import and export packages and their plugins. These APIs are described in the documentation for the two relevant packages, i.e.</dd>
</dl> <ul> <li><b>doctoools::toc::import</b></li> <li><b>doctoools::toc::export</b></li>
</ul> <h2>RELATED FORMATS</h2>
<p>The doctoc format does not stand alone, it has two companion formats. These are called <i>docidx</i> and <i>doctools</i>, and they are intended for the markup of <i>keyword indices</i>, and of general documentation, respectively. They are described in their own sets of documents, starting at the <i>DocTools - Keyword Indices</i> and the <i>DocTools - General</i>, respectively.</p> <h2>PACKAGE OVERVIEW</h2> <pre>                                    ~~~~~~~~~~~ doctools::toc ~~~~~~~~~~~
                                   ~~                   |               ~~
                doctools::toc::export ~~~~~~~~~~~~~~~~~ | ~~~~~~~~~~~~~ doctools::toc::import
                        |                               |                       |
        +---------------+-------------------------+     |    +------------------+---------------+-----------------------+---------------+
        |               |                         |     |    |                  |               |                       |               |
struct:map              =                         |     |    |                  =       doctools::include       struct::map      fileutil::paths
                        |                         |     |    |                  |
                doctools::toc::export::&lt;*&gt;        |     |    |          doctools::toc::import::&lt;*&gt;
                        doctoc                    |     |    |                  doctoc, json
                        json                      |     |    |                  |           \
                        html                      |     |    |          doctools::toc::parse \
                        nroff                     |     |    |                  |             \
                        wiki                      |     |    |  +---------------+              json
                        text                      |     |    |  |               |
                                                doctools::toc::structure        |
                                                                                |
                                                                        +-------+---------------+
                                                                        |                       |
          doctools::html  doctools::html::cssdefaults           doctools::tcl::parse    doctools::msgcat
                |                                                                               |
          doctools::text  doctools::nroff::man_macros                                           =
                                                                                                |
                                                                                        doctools::msgcat::toc::&lt;*&gt;
                                                                                                c, en, de, fr
                                                                                                (fr == en for now)
        ~~      Interoperable objects, without actual package dependencies
        --      Package dependency, higher requires lower package
        =       Dynamic dependency through plugin system
        &lt;*&gt;     Multiple packages following the given form of naming.
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>doctoc_intro, doctools, doctools2doc_introduction, doctools2idx_introduction, doctools_lang_cmdref, doctools_lang_faq, doctools_lang_intro, doctools_lang_syntax, doctools_plugin_apiref</p> <h2>KEYWORDS</h2>
<p>contents, conversion, formatting, markup, parsing, plugin, semantic markup, table of contents</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
