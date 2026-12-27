---
title: "PerlIO::via(3)"
name: "perlio-via"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlio-via/"
description: "PerlIO::via – Helper class for PerlIO layers implemented in perl"
---

<p>PerlIO::via – Helper class for PerlIO layers implemented in perl</p> <h2>SYNOPSIS</h2>
<pre><code>   use PerlIO::via::Layer;
   open($fh,"&lt;:via(Layer)",...);
   use Some::Other::Package;
   open($fh,"&gt;:via(Some::Other::Package)",...);</code></pre><h2>DESCRIPTION</h2>
<p>The PerlIO::via module allows you to develop PerlIO layers in Perl, without having to go into the nitty gritty of programming C with XS as the interface to Perl.</p>
<p>One example module, PerlIO::via::QuotedPrint, is included with Perl 5.8.0, and more example modules are available from CPAN, such as PerlIO::via::StripHTML and PerlIO::via::Base64. The PerlIO::via::StripHTML module for instance, allows you to say:</p>

<pre>        use PerlIO::via::StripHTML;
        open( my $fh, &quot;&lt;:via(StripHTML)&quot;, &quot;index.html&quot; );
        my @line = &lt;$fh&gt;;
</pre>
<p>to obtain the text of an HTML-file in an array with all the HTML-tags automagically removed.</p>
<p>Please note that if the layer is created in the PerlIO::via:: namespace, it does <b>not</b> have to be fully qualified. The PerlIO::via module will prefix the PerlIO::via:: namespace if the specified modulename does not exist as a fully qualified module name.</p> <h2>EXPECTED METHODS</h2>
<p>To create a Perl module that implements a PerlIO layer in Perl (as opposed to in C using XS as the interface to Perl), you need to supply some of the following subroutines. It is recommended to create these Perl modules in the PerlIO::via:: namespace, so that they can easily be located on CPAN and use the default namespace feature of the PerlIO::via module itself.</p>
<p>Please note that this is an area of recent development in Perl and that the interface described here is therefore still subject to change (and hopefully will have better documentation and more examples).</p>
<p>In the method descriptions below <i>$fh</i><i></i> will be a reference to a glob which can be treated as a perl file handle. It refers to the layer below. <i></i><i>$fh</i><i></i> is not passed if the layer is at the bottom of the stack, for this reason and to maintain some level of &quot;compatibility&quot; with TIEHANDLE classes it is passed last.</p>
<dl> 
<dt>$class-&gt;PUSHED([$mode,[$fh]])</dt> 
<dd>Should return an object or the class, or -1 on failure. (Compare TIEHANDLE.) The arguments are an optional mode string (&quot;r&quot;, &quot;w&quot;, &quot;w+&quot;, ...) and a filehandle for the PerlIO layer below. Mandatory. <p>When the layer is pushed as part of an &quot;open&quot; call, &quot;PUSHED&quot; will be called <i>before</i> the actual open occurs, whether that be via &quot;OPEN&quot;, &quot;SYSOPEN&quot;, &quot;FDOPEN&quot; or by letting a lower layer do the open.</p> </dd> 
<dt>$obj-&gt;POPPED([$fh])</dt> 
<dd>Optional - called when the layer is about to be removed.</dd> 
<dt>$obj-&gt;UTF8($belowFlag,[$fh])</dt> 
<dd>Optional - if present it will be called immediately after PUSHED has returned. It should return a true value if the layer expects data to be UTF-8 encoded. If it returns true, the result is as if the caller had done  <pre>   &quot;:via(YourClass):utf8&quot;
    </pre> <p>If not present or if it returns false, then the stream is left with the UTF-8 flag clear. The <i>$belowFlag</i><i></i> argument will be true if there is a layer below and that layer was expecting UTF-8.</p> </dd> 
<dt>$obj-&gt;OPEN($path,$mode,[$fh])</dt> 
<dd>Optional - if not present a lower layer does the open. If present, called for normal opens after the layer is pushed. This function is subject to change as there is no easy way to get a lower layer to do the open and then regain control.</dd> 
<dt>$obj-&gt;BINMODE([$fh])</dt> 
<dd>Optional - if not present the layer is popped on binmode($fh) or when &quot;:raw&quot; is pushed. If present it should return 0 on success, -1 on error, or undef to pop the layer.</dd> 
<dt>$obj-&gt;FDOPEN($fd,[$fh])</dt> 
<dd>Optional - if not present a lower layer does the open. If present, called after the layer is pushed for opens which pass a numeric file descriptor. This function is subject to change as there is no easy way to get a lower layer to do the open and then regain control.</dd> 
<dt>$obj-&gt;SYSOPEN($path,$imode,$perm,[$fh])</dt> 
<dd>Optional - if not present a lower layer does the open. If present, called after the layer is pushed for sysopen style opens which pass a numeric mode and permissions. This function is subject to change as there is no easy way to get a lower layer to do the open and then regain control.</dd> 
<dt>$obj-&gt;FILENO($fh)</dt> 
<dd>Returns a numeric value for a Unix-like file descriptor. Returns -1 if there isn't one. Optional. Default is fileno($fh).</dd> 
<dt>$obj-&gt;READ($buffer,$len,$fh)</dt> 
<dd>Returns the number of octets placed in $buffer (must be undef to indicate an error or a non-negative integer less than or equal to the minimum of $len and the length of the updated $buffer). Optional. Default is to use FILL instead.</dd> 
<dt>$obj-&gt;WRITE($buffer,$fh)</dt> 
<dd>Returns the number of octets from $buffer that have been successfully written.</dd> 
<dt>$obj-&gt;FILL($fh)</dt> 
<dd>Should return a string to be placed in the buffer. Optional. If not provided, must provide READ or reject handles open for reading in PUSHED.</dd> 
<dt>$obj-&gt;CLOSE($fh)</dt> 
<dd>Should return 0 on success, -1 on error. Optional.</dd> 
<dt>$obj-&gt;SEEK($posn,$whence,$fh)</dt> 
<dd>Should return 0 on success, -1 on error. Optional. Default is to fail, but that is likely to be changed in future.</dd> 
<dt>$obj-&gt;TELL($fh)</dt> 
<dd>Returns file position. Optional. Default to be determined.</dd> 
<dt>$obj-&gt;UNREAD($buffer,$fh)</dt> 
<dd>Returns the number of octets from $buffer that have been successfully saved to be returned on future FILL/READ calls. Optional. Default is to push data into a temporary layer above this one.</dd> 
<dt>$obj-&gt;FLUSH($fh)</dt> 
<dd>Flush any buffered write data. May possibly be called on readable handles too. Should return 0 on success, -1 on error.</dd> 
<dt>$obj-&gt;SETLINEBUF($fh)</dt> 
<dd>Optional. No return.</dd> 
<dt>$obj-&gt;CLEARERR($fh)</dt> 
<dd>Optional. No return.</dd> 
<dt>$obj-&gt;ERROR($fh)</dt> 
<dd>Optional. Returns error state. Default is no error until a mechanism to signal error (die?) is worked out.</dd> 
<dt>$obj-&gt;EOF($fh)</dt> 
<dd>Optional. Returns end-of-file state. Default is a function of the return value of FILL or READ.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Check the PerlIO::via:: namespace on CPAN for examples of PerlIO layers implemented in Perl. To give you an idea how simple the implementation of a PerlIO layer can look, a simple example is included here.</p> <h3>Example - a Hexadecimal Handle</h3>
<p>Given the following module, PerlIO::via::Hex :</p>

<pre>    package PerlIO::via::Hex;
    sub PUSHED
    {
     my ($class,$mode,$fh) = @_;
     # When writing we buffer the data
     my $buf = '';
     return bless \$buf,$class;
    }
    sub FILL
    {
     my ($obj,$fh) = @_;
     my $line = &lt;$fh&gt;;
     return (defined $line) ? pack(&quot;H*&quot;, $line) : undef;
    }
    sub WRITE
    {
     my ($obj,$buf,$fh) = @_;
     $$obj .= unpack(&quot;H*&quot;, $buf);
     return length($buf);
    }
    sub FLUSH
    {
     my ($obj,$fh) = @_;
     print $fh $$obj or return -1;
     $$obj = '';
     return 0;
    }
    1;
</pre>
<p>The following code opens up an output handle that will convert any output to a hexadecimal dump of the output bytes: for example &quot;A&quot; will be converted to &quot;41&quot; (on ASCII-based machines, on EBCDIC platforms the &quot;A&quot; will become &quot;c1&quot;)</p>

<pre>    use PerlIO::via::Hex;
    open(my $fh, &quot;&gt;:via(Hex)&quot;, &quot;foo.hex&quot;);
</pre>
<p>and the following code will read the hexdump in and convert it on the fly back into bytes:</p>

<pre>    open(my $fh, &quot;&lt;:via(Hex)&quot;, &quot;foo.hex&quot;);
</pre>
