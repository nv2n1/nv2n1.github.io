---
title: "yaz-asncomp(1)"
name: "yaz-asncomp"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaz-asncomp/"
description: "yaz-asncomp – YAZ ASN.1 compiler"
---

<p>yaz-asncomp – YAZ ASN.1 compiler</p> <h2>SYNOPSIS</h2>
<pre><code>yaz-asncomp [-v] [-c cfile] [-h hfile] [-p pfile] [-d config] [-I includeout] [-i includedir] [-m module] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>yaz-asncomp</b> is an ASN.1 compiler that reads an ASN.1 specification in <i>filename</i> and produces C/C++ definitions and BER encoders/decoders for it.</p>
<p>The produced C/C++ code and header files uses the ODR module of YAZ which is a library that encodes/decodes/prints BER packages. <b>yaz-asncomp</b> allows you to specify name of resulting source via options. Alternatively, you can specify a DEFINITIONS file, which provides customized output to many output files - if the ASN.1 specification file consists of many modules.</p>
<p>This utility is written in Tcl. Any version of Tcl should work.</p> <h2>OPTIONS</h2>
<p>-v</p>
<p>Makes the ASN.1 compiler print more verbose about the various stages of operations.</p>
<p>-c <i>cfile</i></p>
<p>Specifies the name of the C/C++ file with encoders/decoders.</p>
<p>-h <i>hfile</i></p>
<p>Specifies the name of header file with definitions.</p>
<p>-p <i>pfile</i></p>
<p>Specifies the name of the a private header file with definitions. By default all definitions are put in header file (option -h).</p>
<p>-d <i>dfile</i></p>
<p>Specifies the name of a definitions file.</p>
<p>-I <i>iout</i></p>
<p>Specifies first part of directory in which header files are written.</p>
<p>-i <i>idir</i></p>
<p>Specifies second part of directory in which header files are written.</p>
<p>-m <i>module</i></p>
<p>Specifies that ASN.1 compiler should only process the module given. If this option is not specified, all modules in the ASN.1 file are processed.</p> <h2>DEFINITIONS FILE</h2>
<p>The definitions file is really a Tcl script but follows traditional rules for Shell like configuration files. That is # denotes the beginning of a comment. Definitions are line oriented. The definitions files usually consist of a series of variable assignments of the form:</p>
<p>set <i>name</i> <i>value</i></p>
<p>Available variables are:</p>
<p>default-prefix</p>
<p>Sets prefix for names in the produced output. The value consists of three tokens: C function prefix, C typedef prefix and preprocessor prefix respectively.</p>
<p>prefix(<i>module</i>)</p>
<p>This value sets prefix values for module <i>module</i>. The value has same form as default-prefix.</p>
<p>filename(<i>module</i>)</p>
<p>Specifies filename for C/header file for module <i>module</i>.</p>
<p>init(<i>module</i>,h)</p>
<p>Code fragment to be put in first part of public header for module <i>module</i>.</p>
<p>body(<i>module</i>,h)</p>
<p>Code fragment to be put in last part of public header for module <i>module</i> (trailer).</p>
<p>init(<i>module</i>,c)</p>
<p>Code fragment to be put in first part of C based encoder/decoder for module <i>module</i>.</p>
<p>body(<i>module</i>,c)</p>
<p>Code fragment to be put in last part of C based encoder/decoder for module <i>module</i> (trailer).</p>
<p>map(<i>module</i>,<i>name</i>)</p>
<p>Maps ASN.1 type in module <i>module</i> of <i>name</i> to value.</p>
<p>membermap(<i>module</i>,<i>name</i>,<i>member</i>)</p>
<p>Maps member <i>member</i> in SEQUENCE/CHOICE of <i>name</i> in module <i>module</i> to value. The value consists of one or two tokens. First token is name of C preprocessor part. Second token is resulting C member name. If second token is omitted the value (one token) is both preprocessor part and C struct,union.</p>
<p>unionmap(<i>module</i>,<i>name</i>,<i>member</i>)</p>
<p>Maps member <i>member</i> in CHOICE of <i>name</i> in module <i>module</i> to value. Value consists of two or three tokens. The first token is name of the integer in the union that is used as selector for the union itself. The second token is name of the union. The third token overrides the name of the CHOICE member; if omitted the member name is used.</p> <h2>FILES</h2>
<p>/usr/share/yaz/z39.50/z.tcl</p>
<p>/usr/share/yaz/z39.50/*.asn</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-yaz/">yaz</a></b>(7)</p>
<p>Section &quot;The ODR Module&quot; in the YAZ manual.</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p>
