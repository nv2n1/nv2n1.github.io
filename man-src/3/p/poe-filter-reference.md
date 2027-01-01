---
title: "POE::Filter::Reference(3)"
name: "poe-filter-reference"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-reference/"
description: "POE::Filter::Reference – freeze and thaw arbitrary Perl data"
---

<p>POE::Filter::Reference – freeze and thaw arbitrary Perl data</p> <h2>SYNOPSIS</h2>
<pre><code>  #!perl
  use YAML;
  use POE qw(Wheel::ReadWrite Filter::Reference);
  POE::Session-&gt;create(
    inline_states =&gt; {
      _start =&gt; sub {
        pipe(my($read, $write)) or die $!;
        $_[HEAP]{io} = POE::Wheel::ReadWrite-&gt;new(
          InputHandle =&gt; $read,
          OutputHandle =&gt; $write,
          Filter =&gt; POE::Filter::Reference-&gt;new(),
          InputEvent =&gt; "got_perl_data",
        );
        $_[HEAP]{io}-&gt;put(
          { key_1 =&gt; 111, key_2 =&gt; 222 }
        );
      },
      got_perl_data =&gt; sub {
        print "Got data:\n", YAML::Dump($_[ARG0]);
        print "Bye!\n";
        delete $_[HEAP]{io};
      }
    }
  );
  POE::Kernel-&gt;run();
  exit;</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::Reference allows programs to send and receive arbitrary Perl data structures without worrying about a line protocol. Its <b>put()</b> method serializes Perl data into a byte stream suitable for transmission. <b>get_one()</b> parses the data structures back out of such a stream.</p>
<p>By default, POE::Filter::Reference uses Storable to do its magic. A different serializer may be specified at construction time.</p> <h2>PUBLIC FILTER METHODS</h2> <h3>new</h3>
<p><b>new()</b> creates and initializes a POE::Filter::Reference object. It accepts a list of named parameters.</p>
<p><i>Serializer</i></p>
<p>Any class that supports <b>nfreeze()</b> (or <b>freeze()</b>) and <b>thaw()</b> may be used as a Serializer. If a Serializer implements both <b>nfreeze()</b> and <b>freeze()</b>, then the &quot;network&quot; (nfreeze) version will be used.</p>
<p>Serializer may be a class name:</p>

<pre>  # Use Storable explicitly, specified by package name.
  my $filter = POE::Filter::Reference-&gt;newer( Serializer=&gt;&quot;Storable&quot; );
  # Use YAML instead.  Compress its output, as it may be verbose.
  my $filter = POE::Filter::Reference-&gt;new(&quot;YAML&quot;, 1);
</pre>
<p>Serializer may also be an object:</p>

<pre>  # Use an object.
  my $serializer = Data::Serializer::Something-&gt;new();
  my $filter = POE::Filter::Reference-&gt;newer( Serializer =&gt; $serializer );
</pre>
<p>If Serializer is omitted or undef, the Reference filter will try to use Storable, FreezeThaw, and YAML in that order. POE::Filter::Reference will die if it cannot find one of these serializers, but this rarely happens now that Storable and YAML are bundled with Perl.</p>
<p><i>Compression</i></p>
<p>If Compression is true, Compress::Zlib will be called upon to reduce the size of serialized data. It will also decompress the incoming stream data.</p>
<p><i>MaxBuffer</i></p>
<p>&quot;MaxBuffer&quot; sets the maximum amount of data that the filter will hold onto while trying to build a new reference. Defaults to 512 MB.</p>
<p><i>NoFatals</i></p>
<p>If NoFatals is true, messages will be thawed inside a block eval. By default, however, <b>thaw()</b> is allowed to die normally. If an error occurs while NoFatals is in effect, POE::Filter::Reference will return a string containing the contents of $@ at the time the eval failed. So when using NoFatals, it's important to check whether input is really a reference:</p>

<pre>  sub got_reference {
    my $message = $_[ARG0];
    if (ref $message) {
      print &quot;Got data:\n&quot;, YAML::Dump($message);
    }
    else {
      warn &quot;Input decode error: $message\n&quot;;
    }
  }
</pre>
<p><b>new()</b> will try to load any classes it needs for &quot;Compression&quot; or &quot;Serializer&quot;.</p> <h3>new [SERIALIZER [, COMPRESSION [, NO_FATALS]]]</h3>
<p>This is the old constructor synatx. It does not conform to the normal POE::Filter constructor parameter syntax. Please use the new syntax instead.</p>
<p>Calling &quot;new&quot; like this is equivalent to</p>

<pre>    POE::Filter::Reference-&gt;new( Serializer =&gt; SERIALIZER,
                                 Compression =&gt; COMPRESSION,
                                 NoFatals  =&gt; NO_FATALS );
</pre>
<p>Please note that if you have a custom serializer class called &quot;Serializer&quot; you will have to update your code to the new syntax.</p> <h2>SERIALIZER API</h2>
<p>Here's what POE::Filter::Reference expects of its serializers.</p> <h3>thaw SERIALIZED</h3>
<p><b>thaw()</b> is required. It accepts two parameters: $self and a scalar containing a SERIALIZED byte stream representing a single Perl data structure. It returns a reconstituted Perl data structure.</p>

<pre>  sub thaw {
    my ($self, $stream) = @_;
    my $reference = $self-&gt;_deserialization_magic($stream);
    return $reference;
  }
</pre> <h3>nfreeze REFERENCE</h3>
<p>Either <b>nfreeze()</b> or <b>freeze()</b> is required. They behave identically, except that <b>nfreeze()</b> is guaranteed to be portable across networks and between machine architectures.</p>
<p>These freezers accept two parameters: $self and a REFERENCE to Perl data. They return a serialized version of the REFERENCEd data.</p>

<pre>  sub nfreeze {
    my ($self, $reference) = @_;
    my $stream = $self-&gt;_serialization_magic($reference);
    return $stream;
  }
</pre> <h3>freeze REFERENCE</h3>
<p><b>freeze()</b> is an alternative form of <b>nfreeze()</b>. It has the same call signature as <b>nfreeze()</b>, but it doesn't guarantee that serialized data will be portable across machine architectures.</p>
<p>If you must choose between implementing <b>freeze()</b> and <b>nfreeze()</b> for use with POE::Filter::Reference, go with <b>nfreeze()</b>.</p> <h2>SEE ALSO</h2>
<p>Please see POE::Filter for documentation regarding the base interface.</p>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p> <h2>BUGS</h2>
<p>Not so much bugs as caveats:</p>
<p>It's important to use identical serializers on each end of a connection. Even different versions of the same serializer can break data in transit.</p>
<p>Most (if not all) serializers will re-bless data at the destination, but many of them will not load the necessary classes to make those blessings work. Make sure the same classes and versions are available on either end of the wire.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>The Reference filter was contributed by Artur Bergman, with changes by Philip Gwyn.</p>
<p>Please see POE for more information about authors and contributors.</p>
