---
title: "Parse::PlainConfig::Constants(3)"
name: "parse-plainconfig-constants"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-plainconfig-constants/"
description: "Parse::PlainConfig::Constants – PPC Constants"
---

<p>Parse::PlainConfig::Constants – PPC Constants</p> <h2>VERSION</h2>
<p>$Id: lib/Parse/PlainConfig/Constants.pm, 3.07 2024/01/10 13:32:06 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::PlainConfig::Constants;
    $scalarType = PPC_SCALAR;
    $arrayType  = PPC_ARRAY;
    $hashType   = PPC_HASH;
    $hdocType   = PPC_HDOC;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a number of constants that are used mostly internally. That said, the default export provides the basic data types you'll need to declare your parameter types.</p>
<p>You can also export debug level constants to provide trace information out to <b>STDERR</b>.</p> <h2>SUBROUTINES/METHODS</h2>
<p>None.</p> <h2>CONSTANTS</h2>
<p>THere are three export sets provided by this module:</p>

<pre>    Set     Description
    ----------------------------------------------------
    std     Parameter data type constants
    debug   Debug level constants
    all     All constants (including internall constants
</pre> <h3>std</h3>
<p><i>PPC_SCALAR</i></p>
<p>Scalar data type. Leading and trailing white space is trimmed.</p>
<p><i>PPC_ARRAY</i></p>
<p>Array data type. Leading and trailing white space for all elements is trimmed.</p>
<p><i>PPC_HASH</i></p>
<p>Hash data type. Leading and trailing white space for all keys and values is trimmed.</p>
<p><i>PPC_HDOC</i></p>
<p>Here doc data type. Functionally equivalent to PPC_SCALAR.</p> <h3>debug</h3>
<p>The higher the debug level the more verbose the output.</p>
<p><i>PPCDLEVEL1</i></p>
<p><i>PPCDLEVEL2</i></p>
<p><i>PPCDLEVEL3</i></p> <h3>all</h3> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o Exporter</dt> 

</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is licensed under the same terms as Perl, itself. Please see http://dev.perl.org/licenses/ for more information.</p>
<p>(c) 2016 - 2023, Arthur Corliss (corliss@digitalmages.com)</p>
