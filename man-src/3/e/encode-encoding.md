---
title: "Encode::Encoding(3)"
name: "encode-encoding"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-encoding/"
description: "Encode::Encoding – Encode Implementation Base Class"
---

<p>Encode::Encoding – Encode Implementation Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Encode::MyEncoding;
  use parent qw(Encode::Encoding);
  __PACKAGE__-&gt;Define(qw(myCanonical myAlias));</code></pre><h2>DESCRIPTION</h2>
<p>As mentioned in Encode, encodings are (in the current implementation at least) defined as objects. The mapping of encoding name to object is via the %Encode::Encoding hash. Though you can directly manipulate this hash, it is strongly encouraged to use this base class module and add <b>encode()</b> and <b>decode()</b> methods.</p> <h3>Methods you should implement</h3>
<p>You are strongly encouraged to implement methods below, at least either <b>encode()</b> or <b>decode()</b>.</p>
<dl> 
<dt>-&gt;encode($string [,$check])</dt> 
<dd>MUST return the octet sequence representing <i>$string</i><i></i>.</dd>
</dl> <ul> <li>If <i>$check</i><i></i> is true, it SHOULD modify <i></i><i>$string</i><i></i> in place to remove the converted part (i.e. the whole string unless there is an error). If <b>perlio_ok()</b> is true, SHOULD becomes MUST.</li> <li>If an error occurs, it SHOULD return the octet sequence for the fragment of string that has been converted and modify $string in-place to remove the converted part leaving it starting with the problem fragment. If <b>perlio_ok()</b> is true, SHOULD becomes MUST.</li> <li>If <i>$check</i><i></i> is false then &quot;encode&quot; MUST make a &quot;best effort&quot; to convert the string - for example, by using a replacement character.</li>
</ul> 
<dl> 
<dt>-&gt;decode($octets [,$check])</dt> 
<dd>MUST return the string that <i>$octets</i><i></i> represents.</dd>
</dl> <ul> <li>If <i>$check</i><i></i> is true, it SHOULD modify <i></i><i>$octets</i><i></i> in place to remove the converted part (i.e. the whole sequence unless there is an error). If <b>perlio_ok()</b> is true, SHOULD becomes MUST.</li> <li>If an error occurs, it SHOULD return the fragment of string that has been converted and modify $octets in-place to remove the converted part leaving it starting with the problem fragment. If <b>perlio_ok()</b> is true, SHOULD becomes MUST.</li> <li>If <i>$check</i><i></i> is false then &quot;decode&quot; should make a &quot;best effort&quot; to convert the string - for example by using Unicode's &quot;\x{FFFD}&quot; as a replacement character.</li>
</ul> 
<p>If you want your encoding to work with encoding pragma, you should also implement the method below.</p>
<dl> 
<dt>-&gt;cat_decode($destination, $octets, $offset, $terminator [,$check])</dt> 
<dd>MUST decode <i>$octets</i><i></i> with <i></i><i>$offset</i><i></i> and concatenate it to <i></i><i>$destination</i><i></i>. Decoding will terminate when $terminator (a string) appears in output. <i></i><i>$offset</i><i></i> will be modified to the last $octets position at end of decode. Returns true if $terminator appears output, else returns false.</dd>
</dl> <h3>Other methods defined in Encode::Encodings</h3>
<p>You do not have to override methods shown below unless you have to.</p>
<dl> 
<dt>-&gt;name</dt> 
<dd>Predefined As:  <pre>  sub name  { return shift-&gt;{'Name'} }
    </pre> <p>MUST return the string representing the canonical name of the encoding.</p> </dd> 
<dt>-&gt;mime_name</dt> 
<dd>Predefined As:  <pre>  sub mime_name{
    return Encode::MIME::Name::get_mime_name(shift-&gt;name);
  }
    </pre> <p>MUST return the string representing the IANA charset name of the encoding.</p> </dd> 
<dt>-&gt;renew</dt> 
<dd>Predefined As:  <pre>  sub renew {
    my $self = shift;
    my $clone = bless { %$self } =&gt; ref($self);
    $clone-&gt;{renewed}++;
    return $clone;
  }
    </pre> <p>This method reconstructs the encoding object if necessary. If you need to store the state during encoding, this is where you clone your object.</p> <p>PerlIO ALWAYS calls this method to make sure it has its own private encoding object.</p> </dd> 
<dt>-&gt;renewed</dt> 
<dd>Predefined As:  <pre>  sub renewed { $_[0]-&gt;{renewed} || 0 }
    </pre> <p>Tells whether the object is renewed (and how many times). Some modules emit &quot;Use of uninitialized value in null operation&quot; warning unless the value is numeric so return 0 for false.</p> </dd> 
<dt>-&gt;<b>perlio_ok()</b></dt> 
<dd>Predefined As:  <pre>  sub perlio_ok { 
    return eval { require PerlIO::encoding } ? 1 : 0;
  }
    </pre> <p>If your encoding does not support PerlIO for some reasons, just;</p>  <pre> sub perlio_ok { 0 }
    </pre> </dd> 
<dt>-&gt;<b>needs_lines()</b></dt> 
<dd>Predefined As:  <pre>  sub needs_lines { 0 };
    </pre> <p>If your encoding can work with PerlIO but needs line buffering, you MUST define this method so it returns true. 7bit ISO-2022 encodings are one example that needs this. When this method is missing, false is assumed.</p> </dd>
</dl> <h3>Example: Encode::ROT13</h3>
<pre>  package Encode::ROT13;
  use strict;
  use parent qw(Encode::Encoding);
  __PACKAGE__-&gt;Define('rot13');
  sub encode($$;$){
      my ($obj, $str, $chk) = @_;
      $str =~ tr/A-Za-z/N-ZA-Mn-za-m/;
      $_[1] = '' if $chk; # this is what in-place edit means
      return $str;
  }
  # Jr pna or ynml yvxr guvf;
  *decode = \&amp;encode;
  1;
</pre> <h2>Why the heck Encode API is different?</h2>
<p>It should be noted that the <i>$check</i><i></i> behaviour is different from the outer public API. The logic is that the &quot;unchecked&quot; case is useful when the encoding is part of a stream which may be reporting errors (e.g. STDERR). In such cases, it is desirable to get everything through somehow without causing additional errors which obscure the original one. Also, the encoding is best placed to know what the correct replacement character is, so if that is the desired behaviour then letting low level code do it is the most efficient.</p>
<p>By contrast, if <i>$check</i><i></i> is true, the scheme above allows the encoding to do as much as it can and tell the layer above how much that was. What is lacking at present is a mechanism to report what went wrong. The most likely interface will be an additional method call to the object, or perhaps (to avoid forcing per-stream objects on otherwise stateless encodings) an additional parameter.</p>
<p>It is also highly desirable that encoding classes inherit from &quot;Encode::Encoding&quot; as a base class. This allows that class to define additional behaviour for all encoding objects.</p>

<pre>  package Encode::MyEncoding;
  use parent qw(Encode::Encoding);
  __PACKAGE__-&gt;Define(qw(myCanonical myAlias));
</pre>
<p>to create an object with &quot;bless {Name =&gt; ...}, $class&quot;, and call define_encoding. They inherit their &quot;name&quot; method from &quot;Encode::Encoding&quot;.</p> <h3>Compiled Encodings</h3>
<p>For the sake of speed and efficiency, most of the encodings are now supported via a <i>compiled form</i>: XS modules generated from UCM files. Encode provides the enc2xs tool to achieve that. Please see enc2xs for more details.</p> <h2>SEE ALSO</h2>
<p>perlmod, enc2xs</p>
