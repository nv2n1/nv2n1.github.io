---
title: "Filter::decrypt(3)"
name: "filter-decrypt"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-decrypt/"
description: "Filter::decrypt – template for a decrypt source filter"
---

<p>Filter::decrypt – template for a decrypt source filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Filter::decrypt ;</code></pre><h2>DESCRIPTION</h2>
<p>This is a sample decrypting source filter.</p>
<p>Although this is a fully functional source filter and it does implement a <i>very</i> simple decrypt algorithm, it is <i>not</i> intended to be used as it is supplied. Consider it to be a template which you can combine with a proper decryption algorithm to develop your own decryption filter.</p> <h2>WARNING</h2>
<p>It is important to note that a decryption filter can <i>never</i> provide complete security against attack. At some point the parser within Perl needs to be able to scan the original decrypted source. That means that at some stage fragments of the source will exist in a memory buffer.</p>
<p>Also, with the introduction of the Perl Compiler backend modules, and the B::Deparse module in particular, using a Source Filter to hide source code is becoming an increasingly futile exercise.</p>
<p>The best you can hope to achieve by decrypting your Perl source using a source filter is to make it unavailable to the casual user.</p>
<p>Given that proviso, there are a number of things you can do to make life more difficult for the prospective cracker.</p>
<dl> 
<dt>1.</dt> 
<dd>Strip the Perl binary to remove all symbols.</dd> 
<dt>2.</dt> 
<dd>Build the decrypt extension using static linking. If the extension is provided as a dynamic module, there is nothing to stop someone from linking it at run time with a modified Perl binary.</dd> 
<dt>3.</dt> 
<dd>Do not build Perl with &quot;-DDEBUGGING&quot;. If you do then your source can be retrieved with the &quot;-DP&quot; command line option. <p>The sample filter contains logic to detect the &quot;DEBUGGING&quot; option.</p> </dd> 
<dt>4.</dt> 
<dd>Do not build Perl with C debugging support enabled.</dd> 
<dt>5.</dt> 
<dd>Do not implement the decryption filter as a sub-process (like the cpp source filter). It is possible to peek into the pipe that connects to the sub-process.</dd> 
<dt>6.</dt> 
<dd>Check that the Perl Compiler isn't being used. <p>There is code in the BOOT: section of decrypt.xs that shows how to detect the presence of the Compiler. Make sure you include it in your module.</p> <p>Assuming you haven't taken any steps to spot when the compiler is in use and you have an encrypted Perl script called &quot;myscript.pl&quot;, you can get access the source code inside it using the perl Compiler backend, like this</p>  <pre>    perl -MO=Deparse myscript.pl
    </pre> <p>Note that even if you have included the BOOT: test, it is still possible to use the Deparse module to get the source code for individual subroutines.</p> </dd> 
<dt>7.</dt> 
<dd>Do not use the decrypt filter as-is. The algorithm used in this filter has been purposefully left simple.</dd>
</dl>
<p>If you feel that the source filtering mechanism is not secure enough you could try using the unexec/undump method. See the Perl FAQ for further details.</p> <h2>EXAMPLES</h2>
<p>See /usr/share/doc/libfilter-perl/examples/decrypt/ for examples of encryption and decryption scripts using this filter.</p> <h2>AUTHOR</h2>
<p>Paul Marquess</p> <h2>DATE</h2>
<p>19th December 1995</p>
