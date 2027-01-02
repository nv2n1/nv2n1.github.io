---
title: "CGI::FormBuilder::Source(3)"
name: "cgi-formbuilder-source"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-formbuilder-source/"
description: "CGI::FormBuilder::Source – Source adapters for FormBuilder"
---

<p>CGI::FormBuilder::Source – Source adapters for FormBuilder</p> <h2>SYNOPSIS</h2>
<pre><code>    # Define a source adapter
    package CGI::FormBuilder::Source::Whatever;
    sub new {
        my $self  = shift;
        my $class = ref($self) || $self;
        my %opt   = @_;
        return bless \%opt, $class;
    }
    sub parse {
        my $self = shift;
        my $file = shift || $self-&gt;{source};
        # open the file and parse it, or whatever
        my %formopt;
        open(F, "&lt;$file") || die "Can't read $file: $!";
        while (&lt;F&gt;) {
            # ... do stuff to the line ...
            $formopt{$fb_option} = $fb_value;
        }
        # return hash of $form options
        return wantarray ? %formopt : \%formopt;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This documentation describes the usage of <b>FormBuilder</b> sources, as well as how to write your own source adapter.</p>
<p>An external source is invoked by using the &quot;source&quot; option to the top-level new() method:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    source =&gt; 'source_file.conf'
               );
</pre>
<p>This example points to a filename that contains a file following the &quot;CGI::FormBuilder::Source::File&quot; layout. Like with the &quot;template&quot; option, you can also specify &quot;source&quot; as a reference to a hash, allowing you to use other source adapters:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    source =&gt; {
                        type =&gt; 'File',
                        source =&gt; '/path/to/source.conf',
                    }
               );
</pre>
<p>The &quot;type&quot; option specifies the name of the source adapter. Currently accepted types are:</p>

<pre>    File  -  CGI::FormBuilder::Source::File
</pre>
<p>In addition to one of these types, you can also specify a complete package name, in which case that module will be autoloaded and its new() and parse() routines used. For example:</p>

<pre>    my $form = CGI::FormBuilder-&gt;new(
                    fields =&gt; \@fields,
                    source =&gt; {
                        type =&gt; 'My::Source::Module',
                        somefile =&gt; '/path/to/source.conf',
                    }
               );
</pre>
<p>All other options besides &quot;type&quot; are passed to the constructor for that source module verbatim, so it's up to you and/or the source module on how these additional options should be handled.</p> <h2>SEE ALSO</h2>
<p>CGI::FormBuilder, CGI::FormBuilder::Source::File,</p> <h2>REVISION</h2>
<p>$Id: Source.pm 100 2007-03-02 18:13:13Z nwiger $</p> <h2>AUTHOR</h2>
<p>Copyright (c) Nate Wiger &lt;http://nateware.com&gt;. All Rights Reserved.</p>
<p>This module is free software; you may copy this under the terms of the GNU General Public License, or the Artistic License, copies of which should have accompanied your Perl kit.</p>
