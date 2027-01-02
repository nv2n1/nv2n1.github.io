---
title: "Data::Printer::Config(3)"
name: "data-printer-config"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-config/"
description: "Data::Printer::Config – Load run-control (.dataprinter) files for Data::Printer"
---

<p>Data::Printer::Config – Load run-control (.dataprinter) files for Data::Printer</p> <h2>DESCRIPTION</h2>
<p>This module is used internally to load &quot;.dataprinter&quot; files.</p> <h2>THE RC FILE</h2>
<pre>    # line comments are ok with &quot;#&quot; or &quot;;&quot;
    ; this is also a full line comment.
    ; Comments at the end of a line (inline) are not allowed
    multiline  = 0
    hash_max   = 5
    array_max  = 5
    string_max = 50
    # use quotes if you need spaces to be significant:
    hash_separator = &quot; =&gt; &quot;
    class.show_methods = none
    class.internals    = 0
    filters = DB, Web
    # if you tag a class, those settings will override your basic ones
    # whenever you call p() inside that class.
    [MyApp::Some::Class]
    multiline = 1
    show_tainted: 1
    class.format_inheritance = lines
    filters = MyAwesomeDebugFilter
    [Other::Class]
    theme = Monokai
    ; use &quot;begin filter NAME&quot; and &quot;end filter&quot; to add custom filter code.
    ; it will expose $obj (the data structure to be parsed) and $ddp
    ; (data printer's object). YOU MAY ONLY DO THIS IF YOUR FILE IS ONLY
    ; READABLE AND WRITEABLE BY THE USER (i.e. chmod 0600).
    begin filter HTTP::Request
        return $ddp-&gt;maybe_colorize($obj-&gt;method . ' ' . $obj-&gt;uri, 'string')
             . $obj-&gt;decoded_content;
    end filter
</pre> <h2>PUBLIC INTERFACE</h2>
<p>This module is not meant for public use. However, because Data::Printer changed the format of the configuration file, we provide the following public function for people to use:</p> <h3>convert( $filename )</h3>
<pre>    perl -MDDP -E 'say Data::Printer::Config::convert( q(/path/to/my/.dataprinter) )'
</pre>
<p>Loads a deprecated (pre-1.0) configuration file and returns a string with a (hopefully) converted version, which you can use for newer (post-1.0) versions.</p>
<p>Other public functions, not really meant for general consumption, are:</p>
<dl> 
<dt>•</dt> 
<dd>load_rc_file( $filename ) - loads a configuration file and returns the associated data structure. If no filename is provided, looks for &quot;.dataprinter&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Printer</p>
