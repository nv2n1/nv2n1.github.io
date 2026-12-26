---

title: "perlvos(1)"
name: "perlvos"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlvos/"
description: "perlvos – Perl for Stratus OpenVOS"
---

<p>perlvos – Perl for Stratus OpenVOS</p> <h2>SYNOPSIS</h2>
<p>This file contains notes for building perl on the Stratus OpenVOS operating system. Perl is a scripting or macro language that is popular on many systems. See perlbook for a number of good books on Perl.</p><p>These are instructions for building Perl from source. This version of Perl requires the dynamic linking support that is found in OpenVOS Release 17.1 and thus is not supported on OpenVOS Release 17.0 or earlier releases.</p><p>If you are running VOS Release 14.4.1 or later, you can obtain a pre-compiled, supported copy of perl by purchasing the GNU Tools product from Stratus Technologies.</p><h2>BUILDING PERL FOR OPENVOS</h2>
<p>To build perl from its source code on the Stratus V Series platform you must have OpenVOS Release 17.1.0 or later, GNU Tools Release 3.5 or later, and the C/POSIX Runtime Libraries.</p>
<p>Follow the normal instructions for building perl; e.g., enter bash, run the Configure script, then use &quot;gmake&quot; to build perl.</p> <h2>INSTALLING PERL IN OPENVOS</h2>
<dl> 
<dt>1.</dt> 
<dd>After you have built perl using the Configure script, ensure that you have modify and default write permission to &quot;&gt;system&gt;ported&quot; and all subdirectories. Then type  <pre>     gmake install
    </pre> </dd> 
<dt>2.</dt> 
<dd>While there are currently no architecture-specific extensions or modules distributed with perl, the following directories can be used to hold such files (replace the string VERSION by the appropriate version number):  <pre>     &gt;system&gt;ported&gt;lib&gt;perl5&gt;VERSION&gt;i786
    </pre> </dd> 
<dt>3.</dt> 
<dd>Site-specific perl extensions and modules can be installed in one of two places. Put architecture-independent files into:  <pre>     &gt;system&gt;ported&gt;lib&gt;perl5&gt;site_perl&gt;VERSION
    </pre> <p>Put site-specific architecture-dependent files into one of the following directories:</p>  <pre>     &gt;system&gt;ported&gt;lib&gt;perl5&gt;site_perl&gt;VERSION&gt;i786
    </pre> </dd> 
<dt>4.</dt> 
<dd>You can examine the @INC variable from within a perl program to see the order in which Perl searches these directories.</dd>
</dl> <h2>USING PERL IN OPENVOS</h2> <h3>Restrictions of Perl on OpenVOS</h3>
<p>This port of Perl version 5 prefers Unix-style, slash-separated pathnames over OpenVOS-style greater-than-separated pathnames. OpenVOS-style pathnames should work in most contexts, but if you have trouble, replace all greater-than characters by slash characters. Because the slash character is used as a pathname delimiter, Perl cannot process OpenVOS pathnames containing a slash character in a directory or file name; these must be renamed.</p>
<p>This port of Perl also uses Unix-epoch date values internally. As long as you are dealing with ASCII character string representations of dates, this should not be an issue. The supported epoch is January 1, 1980 to January 17, 2038.</p>
<p>See the file pod/perlport.pod for more information about the OpenVOS port of Perl.</p> <h2>TEST STATUS</h2>
<p>A number of the perl self-tests fails for various reasons; generally these are minor and due to subtle differences between common POSIX-based environments and the OpenVOS POSIX environment. Ensure that you conduct sufficient testing of your code to guarantee that it works properly in the OpenVOS environment.</p> <h2>SUPPORT STATUS</h2>
<p>I'm offering this port &quot;as is&quot;. You can ask me questions, but I can't guarantee I'll be able to answer them. There are some excellent books available on the Perl language; consult a book seller.</p>
<p>If you want a supported version of perl for OpenVOS, purchase the OpenVOS GNU Tools product from Stratus Technologies, along with a support contract (or from anyone else who will sell you support).</p> <h2>AUTHOR</h2>
<p>Paul Green (Paul.Green@stratus.com)</p> <h2>LAST UPDATE</h2>
<p>February 28, 2013</p>
