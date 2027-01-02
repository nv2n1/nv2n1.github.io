---
title: "SNMP::MIB::Compiler(3)"
name: "snmp-mib-compiler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-mib-compiler/"
description: "SNMP::MIB::Compiler – a MIB Compiler supporting SMIv1 and SMIv2"
---

<p>SNMP::MIB::Compiler – a MIB Compiler supporting SMIv1 and SMIv2</p> <h2>SYNOPSIS</h2>
<pre><code>    use SNMP::MIB::Compiler;
    my $mib = new SNMP::MIB::Compiler;
    # search MIBs there...
    $mib-&gt;add_path('./mibs', '/foo/bar/mibs');
    # possibly using these extensions...
    $mib-&gt;add_extension('', '.mib', '.my');
    # store the compiled MIBs there..
    $mib-&gt;repository('./out');
    # only accept SMIv2 MIBs
    $mib-&gt;{'accept_smiv1'} = 0;
    $mib-&gt;{'accept_smiv2'} = 1;
    # no debug
    $mib-&gt;{'debug_lexer'}     = 0;
    $mib-&gt;{'debug_recursive'} = 0;
    # store compiled MIBs into files
    $mib-&gt;{'make_dump'}  = 1;
    # read compiled MIBs
    $mib-&gt;{'use_dump'}   = 1;
    # follow IMPORTS clause while compiling
    $mib-&gt;{'do_imports'} = 1;
    # load a precompiled MIB
    $mib-&gt;load('SNMPv2-MIB');
    # compile a new MIB
    $mib-&gt;compile('IF-MIB');
    print $mib-&gt;resolve_oid('ifInOctets'), "\n";
    print $mib-&gt;convert_oid('1.3.6.1.2.1.31.1.1.1.10'), "\n";
    print $mib-&gt;tree('ifMIB');</code></pre><h2>DESCRIPTION</h2>
<pre>    SNMP::MIB::Compiler is a MIB compiler that fully supports
    both SMI(v1) and SMIv2. This module can be use to compile
    MIBs (recursively or not) or load already compiled MIBs for
    later use.
    Some tasks can be performed by the resulting object such as :
      - resolution of object names into object identifiers (OIDs).
        e.g. ifInOctets =&gt; 1.3.6.1.2.1.2.2.1.10
      - convertion of OIDs.
        e.g. 1.3.6.1.2.1.2.1 =&gt;
               iso.org.dod.internet.mgmt.mib-2.interfaces.ifNumber
      - drawing MIB trees.
        e.g. ifTestTable =&gt; ifTestTable
                                |
                                +-- --- ifTestEntry(1)
                                    |
                                    +-- -rw Integer  ifTestId(1)
                                    +-- -rw Integer  ifTestStatus(2)
                                    +-- -rw ObjectID ifTestType(3)
                                    +-- -r- Integer  ifTestResult(4)
                                    +-- -r- ObjectID ifTestCode(5)
                                    +-- -rw String   ifTestOwner(6)
    The MIB to be compiled requires no modification. Everything legal
    according to SMIs is accepted, including MACRO definitions (which
    are parsed but ignored).
    This module is shipped with the basic MIBs usually needed by IMPORTS
    clauses. A lot of IETF MIBs has been successfully tested as well as
    some private ones.
</pre> <h2>Methods</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>&quot;SNMP::MIB::Compiler::new()&quot; <i>class method</i> <p>To create a new MIB, send a <b>new()</b> message to the SNMP::MIB::Compiler class. For example:</p>  <pre>        my $mib = new SNMP::MIB::Compiler;
    </pre> <p>This will create an empty MIB ready to accept both SMIv1 and SMIv2 MIBs. A lot of attributes can be (des)activated to obtain a more or less strict and verbose compiler. The created object is returned.</p> </dd> 
<dt>&quot;add_path&quot;</dt> 
<dd>&quot;SNMP::MIB::Compiler::add_path(p1[,p2[,p3]])&quot; <i>object method</i> <p>Add one or more directories to the search path. This path is used to locate a MIB file when the 'compile' method is invoqued. The current list of paths is returned.</p> <p>Example:</p>  <pre>    # search MIBs in the &quot;mibs&quot; directory (relative
    # to cwd) and in &quot;/foo/bar/mibs&quot; (absolute path)
    $mib-&gt;add_path('./mibs', '/foo/bar/mibs');
    </pre> </dd> 
<dt>&quot;add_extension&quot;</dt> 
<dd>&quot;SNMP::MIB::Compiler::add_extension(e1[,e2[,e3]])&quot; <i>object method</i> <p>Add one or more extensions to the extension list. These extensions are used to locate a MIB file when the 'compile' method is invoqued. All extensions are tested for each directory specified by the <b>add_path()</b> method until one match. The current list of extensions is returned.</p> <p>Example:</p>  <pre>    $mib-&gt;add_path('./mibs', '/foo/bar/mibs');
    $mib-&gt;add_extension('', '.mib');
    $mib-&gt;compile('FOO');
    The order is &quot;./mibs/FOO&quot;, &quot;./mibs/FOO.mib&quot;, &quot;/foo/bar/mibs/FOO&quot;
    and &quot;/foo/bar/mibs/FOO.mib&quot;.
    </pre> </dd> 
<dt>&quot;repository&quot;</dt> 
<dd>&quot;SNMP::MIB::Compiler::repository([dir])&quot; <i>object method</i> <p>If 'dir' is defined, set the directory where compiled MIBs will be stored (using the <b>compile()</b> method) or loaded (using the <b>load()</b> method). The repository MUST be initialized before a MIB can be compiled or loaded. The current repository is returned.</p> <p>Example:</p>  <pre>    $mib-&gt;repository('./out');
    print &quot;Current repository is &quot;, $mib-&gt;repository, &quot;\n&quot;;
    </pre> </dd> 
<dt>&quot;compile&quot;</dt> 
<dd>&quot;SNMP::MIB::Compiler::compile(mib)&quot; <i>object method</i> <p>Compile a MIB given its name. All information contained in this MIB is inserted into the current object and is stored into a file in the repository (see the 'make_dump' attribute). The choosen name is the same as the real MIB name (defined in the MIB itself). If a precompiled MIB already exists in the repository and is newer than the given file, it is used instead of a real compilation (see the 'use_dump' attribute). The compiler can be recursive if IMPORTS clauses are followed (see the 'do_imports' attribute) and in that case, uncompiled MIB names must be explict according to paths and extensions critaeria (see <b>add_path()</b> and <b>add_extensions()</b> methods). The current object is returned.</p> </dd> 
<dt>&quot;load&quot;</dt> 
<dd>&quot;SNMP::MIB::Compiler::load(mib)&quot; <i>object method</i> <p>Load a precompiled MIB given its name. All information contained in this MIB is inserted into the current object. The file is searched in the repository which MUST be initialized. In case of success, returns 1 else returns 0.</p> <p>Example:</p>  <pre>    $mib-&gt;load('SNMPv2-SMI');
    $mib-&gt;load('SNMPv2-MIB');
    </pre> </dd> 
<dt>&quot;resolve_oid&quot;</dt> 
<dd>&quot;SNMP::MIB::Compiler::resolve_oid(node)&quot; <i>object method</i> <p>Example:</p>  <pre>    print $mib-&gt;resolve_oid('ifInOctets'), &quot;\n&quot;;
    </pre> </dd> 
<dt>&quot;convert_oid&quot;</dt> 
<dd>&quot;SNMP::MIB::Compiler::convert_oid(oid)&quot; <i>object method</i> <p>Example:</p>  <pre>    print $mib-&gt;convert_oid('1.3.6.1.2.1.31.1.1.1.10'), &quot;\n&quot;;
    </pre> </dd> 
<dt>&quot;tree&quot;</dt> 
<dd>&quot;SNMP::MIB::Compiler::tree(node)&quot; <i>object method</i> <p>Example:</p>  <pre>    print $mib-&gt;tree('ifMIB');
    </pre> </dd>
</dl> <h2>Attributes</h2>
<dl> 
<dt>&quot;do_imports&quot;</dt> 
 
<dt>&quot;accept_smiv1&quot;</dt> 
 
<dt>&quot;accept_smiv2&quot;</dt> 
 
<dt>&quot;allow_underscore&quot;</dt> 
 
<dt>&quot;allow_lowcase_hstrings&quot;</dt> 
 
<dt>&quot;allow_lowcase_bstrings&quot;</dt> 
 
<dt>&quot;make_dump&quot;</dt> 
 
<dt>&quot;dumpext&quot;</dt> 
 
<dt>&quot;use_dump&quot;</dt> 
 
<dt>&quot;debug_lexer&quot;</dt> 
 
<dt>&quot;debug_recursive&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Currently, it is more a TODO list than a bug list.</p>
<p>- not enough documentation</p>
<p>- not enough methods</p>
<p>- not enough test scripts</p>
<p>- find a better name for compiled MIBs than 'dump's.. even if they are no more than dumps.</p>
<p>If your MIBs can't be compiled by this module, please, double check their syntax. If you really think that they are correct, send them to me including their &quot;uncommon&quot; dependencies.</p> <h2>AUTHOR</h2>
<p>Fabien Tassin (fta@oleane.net)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998, 1999, Fabien Tassin. All rights reserved. It may be used and modified freely, but I do request that this copyright notice remain attached to the file. You may modify this module as you wish, but if you redistribute a modified version, please attach a note listing the modifications you have made.</p>
