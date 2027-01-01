---
title: "MIME::Body(3)"
name: "mime-body"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-body/"
description: "MIME::Body – the body of a MIME message"
---

<p>MIME::Body – the body of a MIME message</p> <h2>SYNOPSIS</h2>
<p>Before reading further, you should see MIME::Tools to make sure that you understand where this module fits into the grand scheme of things. Go on, do it now. I'll wait.</p><p>Ready? Ok...</p><h3>Obtaining bodies</h3><pre><code>   ### Get the bodyhandle of a MIME::Entity object:
   $body = $entity-&gt;bodyhandle;
   ### Create a body which stores data in a disk file:
   $body = new MIME::Body::File "/path/to/file";
   ### Create a body which stores data in an in-core array:
   $body = new MIME::Body::InCore \@strings;</code></pre><h3>Opening, closing, and using IO handles</h3><pre><code>   ### Write data to the body:
   $IO = $body-&gt;open("w")      || die "open body: $!";
   $IO-&gt;print($message);
   $IO-&gt;close                  || die "close I/O handle: $!";
   ### Read data from the body (in this case, line by line):
   $IO = $body-&gt;open("r")      || die "open body: $!";
   while (defined($_ = $IO-&gt;getline)) {
       ### do stuff
   }
   $IO-&gt;close                  || die "close I/O handle: $!";</code></pre><h3>Other I/O</h3><pre><code>   ### Dump the ENCODED body data to a filehandle:
   $body-&gt;print(\*STDOUT);
   ### Slurp all the UNENCODED data in, and put it in a scalar:
   $string = $body-&gt;as_string;
   ### Slurp all the UNENCODED data in, and put it in an array of lines:
   @lines = $body-&gt;as_lines;</code></pre><h3>Working directly with paths to underlying files</h3><pre><code>   ### Where's the data?
   if (defined($body-&gt;path)) {   ### data is on disk:
       print "data is stored externally, in ", $body-&gt;path;
   }
   else {                        ### data is in core:
       print "data is already in core, and is...\n", $body-&gt;as_string;
   }
   ### Get rid of anything on disk:
   $body-&gt;purge;</code></pre><h2>DESCRIPTION</h2>
<p>MIME messages can be very long (e.g., tar files, MPEGs, etc.) or very short (short textual notes, as in ordinary mail). Long messages are best stored in files, while short ones are perhaps best stored in core.</p>
<p>This class is an attempt to define a common interface for objects which contain message data, regardless of how the data is physically stored. The lifespan of a &quot;body&quot; object usually looks like this:</p>
<dl> 
<dt>1.</dt> 
<dd><b>Body object is created by a MIME::Parser during parsing.</b> It's at this point that the actual MIME::Body subclass is chosen, and <b>new()</b> is invoked. (For example: if the body data is going to a file, then it is at this point that the class MIME::Body::File, and the filename, is chosen).</dd> 
<dt>2.</dt> 
<dd><b>Data is written to the body</b> (usually by the MIME parser) like this: The body is opened for writing, via open(&quot;w&quot;). This will trash any previous contents, and return an &quot;I/O handle&quot; opened for writing. Data is written to this I/O handle, via <b>print()</b>. Then the I/O handle is closed, via <b>close()</b>.</dd> 
<dt>3.</dt> 
<dd><b>Data is read from the body</b> (usually by the user application) like this: The body is opened for reading by a user application, via open(&quot;r&quot;). This will return an &quot;I/O handle&quot; opened for reading. Data is read from the I/O handle, via <b>read()</b>, <b>getline()</b>, or <b>getlines()</b>. Then the I/O handle is closed, via <b>close()</b>.</dd> 
<dt>4.</dt> 
<dd><b>Body object is destructed.</b></dd>
</dl>
<p>You can write your own subclasses, as long as they follow the interface described below. Implementers of subclasses should assume that steps 2 and 3 may be repeated any number of times, and in different orders (e.g., 1-2-2-3-2-3-3-3-3-3-2-4).</p>
<p>In any case, once a MIME::Body has been created, you ask to open it for reading or writing, which gets you an &quot;i/o handle&quot;: you then use the same mechanisms for reading from or writing to that handle, no matter what class it is.</p>
<p>Beware: unless you know for certain what kind of body you have, you should <i>not</i> assume that the body has an underlying filehandle.</p> <h2>PUBLIC INTERFACE</h2>
<dl> 
<dt>new ARGS...</dt> 
<dd><i>Class method, constructor.</i> Create a new body. Any ARGS are sent to <b>init()</b>.</dd> 
<dt>init ARGS...</dt> 
<dd><i>Instance method, abstract, initiallizer.</i> This is called automatically by new(), with the arguments given to new(). The arguments are optional, and entirely up to the subclass. The default method does nothing,</dd> 
<dt>as_lines</dt> 
<dd><i>Instance method.</i> Return the contents of the body as an array of lines (each terminated by a newline, with the possible exception of the final one). Returns empty on failure (NB: indistinguishable from an empty body!). <p>Note: the default method gets the data via repeated <b>getline()</b> calls; your subclass might wish to override this.</p> </dd> 
<dt>as_string</dt> 
<dd><i>Instance method.</i> Return the body data as a string (slurping it into core if necessary). Best not to do this unless you're <i>sure</i> that the body is reasonably small! Returns empty string for an empty body, and undef on failure. <p>Note: the default method uses <b>print()</b>, which gets the data via repeated <b>read()</b> calls; your subclass might wish to override this.</p> </dd> 
<dt>binmode [ONOFF]</dt> 
<dd><i>Instance method.</i> With argument, flags whether or not <b>open()</b> should return an I/O handle which has <b>binmode()</b> activated. With no argument, just returns the current value.</dd> 
<dt>is_encoded [ONOFF]</dt> 
<dd><i>Instance method.</i> If set to yes, no decoding is applied on output. This flag is set by MIME::Parser, if the parser runs in <b>decode_bodies</b>(0) mode, so the content is handled unmodified.</dd> 
<dt>dup</dt> 
<dd><i>Instance method.</i> Duplicate the bodyhandle. <p><i>Beware:</i> external data in bodyhandles is <i>not</i> copied to new files! Changing the data in one body's data file, or purging that body, <i>will</i> affect its duplicate. Bodies with in-core data probably need not worry.</p> </dd> 
<dt>open READWRITE</dt> 
<dd><i>Instance method, abstract.</i> This should do whatever is necessary to open the body for either writing (if READWRITE is &quot;w&quot;) or reading (if mode is &quot;r&quot;). <p>This method is expected to return an &quot;I/O handle&quot; object on success, and undef on error. An I/O handle can be any object that supports a small set of standard methods for reading/writing data. See the IO::Handle class for an example.</p> </dd> 
<dt>path [PATH]</dt> 
<dd><i>Instance method.</i> If you're storing the body data externally (e.g., in a disk file), you'll want to give applications the ability to get at that data, for cleanup. This method should return the path to the data, or undef if there is none. <p>Where appropriate, the path <i>should</i> be a simple string, like a filename. With argument, sets the PATH, which should be undef if there is none.</p> </dd> 
<dt>print FILEHANDLE</dt> 
<dd><i>Instance method.</i> Output the body data to the given filehandle, or to the currently-selected one if none is given.</dd> 
<dt>purge</dt> 
<dd><i>Instance method, abstract.</i> Remove any data which resides external to the program (e.g., in disk files). Immediately after a <b>purge()</b>, the <b>path()</b> should return undef to indicate that the external data is no longer available.</dd>
</dl> <h2>SUBCLASSES</h2>
<p>The following built-in classes are provided:</p>

<pre>   Body                 Stores body     When open()ed,
   class:               data in:        returns:
   --------------------------------------------------------
   MIME::Body::File     disk file       IO::Handle
   MIME::Body::Scalar   scalar          IO::Handle
   MIME::Body::InCore   scalar array    IO::Handle
</pre> <h3>MIME::Body::File</h3>
<p>A body class that stores the data in a disk file. Invoke the constructor as:</p>

<pre>    $body = new MIME::Body::File &quot;/path/to/file&quot;;
</pre>
<p>In this case, the path() method would return the given path, so you <i>could</i> say:</p>

<pre>    if (defined($body-&gt;path)) {
        open BODY, $body-&gt;path or die &quot;open: $!&quot;;
        while (&lt;BODY&gt;) {
            ### do stuff
        }
        close BODY;
    }
</pre>
<p>But you're best off not doing this.</p> <h3>MIME::Body::Scalar</h3>
<p>A body class that stores the data in-core, in a simple scalar. Invoke the constructor as:</p>

<pre>    $body = new MIME::Body::Scalar \$string;
</pre>
<p>A single scalar argument sets the body to that value, exactly as though you'd opened for the body for writing, written the value, and closed the body again:</p>

<pre>    $body = new MIME::Body::Scalar &quot;Line 1\nLine 2\nLine 3&quot;;
</pre>
<p>A single array reference sets the body to the result of joining all the elements of that array together:</p>

<pre>    $body = new MIME::Body::Scalar [&quot;Line 1\n&quot;,
                                    &quot;Line 2\n&quot;,
                                    &quot;Line 3&quot;];
</pre> <h3>MIME::Body::InCore</h3>
<p>A body class that stores the data in-core. Invoke the constructor as:</p>

<pre>    $body = new MIME::Body::InCore \$string;
    $body = new MIME::Body::InCore  $string;
    $body = new MIME::Body::InCore \@stringarray
</pre>
<p>A simple scalar argument sets the body to that value, exactly as though you'd opened for the body for writing, written the value, and closed the body again:</p>

<pre>    $body = new MIME::Body::InCore &quot;Line 1\nLine 2\nLine 3&quot;;
</pre>
<p>A single array reference sets the body to the concatenation of all scalars that it holds:</p>

<pre>    $body = new MIME::Body::InCore [&quot;Line 1\n&quot;,
                                    &quot;Line 2\n&quot;,
                                    &quot;Line 3&quot;];
</pre> <h3>Defining your own subclasses</h3>
<p>So you're not happy with files and scalar-arrays? No problem: just define your own MIME::Body subclass, and make a subclass of MIME::Parser or MIME::ParserBase which returns an instance of your body class whenever appropriate in the new_body_for(head) method.</p>
<p>Your &quot;body&quot; class must inherit from MIME::Body (or some subclass of it), and it must either provide (or inherit the default for) the following methods...</p>
<p>The default inherited method <i>should suffice</i> for all these:</p>

<pre>    new
    binmode [ONOFF]
    path
</pre>
<p>The default inherited method <i>may suffice</i> for these, but perhaps there's a better implementation for your subclass.</p>

<pre>    init ARGS...
    as_lines
    as_string
    dup
    print
    purge
</pre>
<p>The default inherited method <i>will probably not suffice</i> for these:</p>

<pre>    open
</pre> <h2>NOTES</h2>
<p>One reason I didn't just use IO::Handle objects for message bodies was that I wanted a &quot;body&quot; object to be a form of completely encapsulated program-persistent storage; that is, I wanted users to be able to write code like this...</p>

<pre>   ### Get body handle from this MIME message, and read its data:
   $body = $entity-&gt;bodyhandle;
   $IO = $body-&gt;open(&quot;r&quot;);
   while (defined($_ = $IO-&gt;getline)) {
       print STDOUT $_;
   }
   $IO-&gt;close;
</pre>
<p>...without requiring that they know anything more about how the $body object is actually storing its data (disk file, scalar variable, array variable, or whatever).</p>
<p>Storing the body of each MIME message in a persistently-open IO::Handle was a possibility, but it seemed like a bad idea, considering that a single multipart MIME message could easily suck up all the available file descriptors on some systems. This risk increases if the user application is processing more than one MIME entity at a time.</p> <h2>SEE ALSO</h2>
<p>MIME::Tools</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>). Dianne Skoll (<i>dianne@skoll.ca</i>)</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Thanks to Achim Bohnet for suggesting that MIME::Parser not be restricted to the use of FileHandles.</p>
<p>#------------------------------ 1;</p>
