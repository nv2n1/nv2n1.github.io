---
title: "Devel::Declare::Interface(3)"
name: "devel-declare-interface"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-declare-interface/"
description: "Devel::Declare::Interface – Interface to Devel-Declare parsers."
---

<p>Devel::Declare::Interface – Interface to Devel-Declare parsers.</p> <h2>DESCRIPTION</h2>
<p>A higher level interface to Devel-Declare. This is the package you will interact with the most when using Devel::Declare::Parser.</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Keyword::Method;
    use strict;
    use warnings;
    use Devel::Declare::Parser;
    # Look at Exporter-Declare to have most of this done for you.
    sub import {
        my $class = shift;
        my $destination = caller;
        enhance( $destination, "make_method", "method" );
        no strict 'refs';
        *{ $destination . '::make_method' } = \&amp;my_keyword;
    }
    sub make_method {
        my ( $name, $code ) = @_;
        my $dest = caller;
        no strict 'refs';
        *{ $destination . '::' . $name } = $code;
    }
    1;</code></pre><h2>API</h2>
<p>The following functions are all exported by default.</p>
<dl> 
<dt>register_parser( $name )</dt> 
 
<dt>register_parser( $name, $class )</dt> 
<dd>Register a parser under a short name. If $class is not provided caller will be used.</dd> 
<dt>get_parser( $name );</dt> 
<dd>Get the parser class by short name.</dd> 
<dt>enhance( $dest_class, $name, $parser );</dt> 
 
<dt>enhance( $dest_class, $name, $parser, $type );</dt> 
<dd>Make $name a keyword in $dest_class that uses $parser. $parser can be a short name or class name. $type defaults to 'const'.</dd>
</dl> <h2>FENNEC PROJECT</h2>
<p>This module is part of the Fennec project. See Fennec for more details. Fennec is a project to develop an extendable and powerful testing framework. Together the tools that make up the Fennec framework provide a potent testing environment.</p>
<p>The tools provided by Fennec are also useful on their own. Sometimes a tool created for Fennec is useful outside the greator framework. Such tools are turned into their own projects. This is one such project.</p>
<dl> 
<dt>Fennec - The core framework</dt> 
<dd>The primary Fennec project that ties them all together.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Devel-Declare-Interface is free software; Standard perl licence.</p>
<p>Devel-Declare-Parser is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
