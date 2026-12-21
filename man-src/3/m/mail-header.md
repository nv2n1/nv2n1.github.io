---
title: "Mail::Header(3)"
name: "mail-header"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-header/"
description: "Mail::Header – manipulate MIME headers"
---

<p>Mail::Header – manipulate MIME headers</p> <h2>SYNOPSIS</h2>
<pre><code> use Mail::Header;
    
 my $head = Mail::Header-&gt;new;
 my $head = Mail::Header-&gt;new( \*STDIN );
 my $head = Mail::Header-&gt;new( [&lt;&gt;], Modify =&gt; 0);</code></pre><h2>DESCRIPTION</h2>
<p>Read, write, create, and manipulate MIME headers, the leading part of each modern e-mail message, but also used in other protocols like HTTP. The fields are kept in Mail::Field objects.</p>
<p>Be aware that the header fields each have a name part, which shall be treated case-insensitive, and a content part, which may be folded over multiple lines.</p>
<p>Mail::Header does not always follow the RFCs strict enough, does not help you with character encodings. It does not use weak references where it could (because those did not exist when the module was written) which costs some performance and make the implementation a little more complicated. The Mail::Message::Head implementation is much newer and therefore better.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$obj-&gt;<b>dup</b>()</dt> 
<dd>Create a duplicate of the current object.</dd> 
<dt>$obj-&gt;<b>new</b>( [$source], [%options] )</dt> 
 
<dt>Mail::Header-&gt;<b>new</b>( [$source], [%options] )</dt> 
<dd>The $source may be either a file descriptor (reference to a GLOB) or a reference to an array. If given the new object will be initialized with headers either from the array of read from the file descriptor. <p>%options is a list of options given in the form of key-value pairs, just like a hash table. Valid options are</p>  <pre> -Option    --Default
  FoldLength  79
  MailFrom    'KEEP'
  Modify      false
    </pre> </dd>
</dl> <dl> 
<dt>FoldLength =&gt; INTEGER</dt> 
<dd>The default length of line to be used when folding header lines. See <b>fold_length()</b>.</dd> 
<dt>MailFrom =&gt; 'IGNORE'|'COERCE'|'KEEP'|'ERROR'</dt> 
<dd>See method <b>mail_from()</b>.</dd> 
<dt>Modify =&gt; BOOLEAN</dt> 
<dd>If this value is <i>true</i> then the headers will be re-formatted, otherwise the format of the header lines will remain unchanged.</dd>
</dl>  <h3>&quot;Fake&quot; constructors</h3>
<p>Be warned that the next constructors all require an already created header object, of which the original content will be destroyed.</p>
<dl> 
<dt>$obj-&gt;<b>empty</b>()</dt> 
<dd>Empty an existing &quot;Mail::Header&quot; object of all lines.</dd> 
<dt>$obj-&gt;<b>extract</b>(ARRAY)</dt> 
<dd>Extract a header from the given array into an existing Mail::Header object. &quot;extract&quot; <b>will modify</b> this array. Returns the object that the method was called on.</dd> 
<dt>$obj-&gt;<b>header</b>( [ARRAY] )</dt> 
<dd>&quot;header&quot; does multiple operations. First it will extract a header from the ARRAY, if given. It will then reformat the header (if reformatting is permitted), and finally return a reference to an array which contains the header in a printable form.</dd> 
<dt>$obj-&gt;<b>header_hashref</b>( [HASH] )</dt> 
<dd>As <b>header()</b>, but it will eventually set headers from a hash reference, and it will return the headers as a hash reference. <p>example:</p>  <pre> $fields-&gt;{From} = 'Tobias Brox &lt;tobix@cpan.org&gt;';
 $fields-&gt;{To}   = ['you@somewhere', 'me@localhost'];
 $head-&gt;header_hashref($fields);
    </pre> </dd> 
<dt>$obj-&gt;<b>read</b>($fh)</dt> 
<dd>Read a header from the given file descriptor into an existing Mail::Header object.</dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>fold_length</b>( [$tag], [$length] )</dt> 
<dd>Set the default fold length for all tags or just one. With no arguments the default fold length is returned. With two arguments it sets the fold length for the given tag and returns the previous value. If only $length is given it sets the default fold length for the current object. <p>In the two argument form &quot;fold_length&quot; may be called as a static method, setting default fold lengths for tags that will be used by <b>all</b> &quot;Mail::Header&quot; objects. See the &quot;fold&quot; method for a description on how &quot;Mail::Header&quot; uses these values.</p> </dd> 
<dt>$obj-&gt;<b>mail_from</b>('IGNORE'|'COERCE'|'KEEP'|'ERROR')</dt> 
<dd>This specifies what to do when a `From ' line is encountered. Valid values are &quot;IGNORE&quot; - ignore and discard the header, &quot;ERROR&quot; - invoke an error (call die), &quot;COERCE&quot; - rename them as Mail-From and &quot;KEEP&quot; - keep them.</dd> 
<dt>$obj-&gt;<b>modify</b>( [$value] )</dt> 
<dd>If $value is <i>false</i> then &quot;Mail::Header&quot; will not do any automatic reformatting of the headers, other than to ensure that the line starts with the tags given.</dd>
</dl> <h3>Processing</h3>
<dl> 
<dt>$obj-&gt;<b>add</b>( $tag, $line [, $index] )</dt> 
<dd>Add a new line to the header. If $tag is &quot;undef&quot; the tag will be extracted from the beginning of the given line. If $index is given, the new line will be inserted into the header at the given point, otherwise the new line will be appended to the end of the header.</dd> 
<dt>$obj-&gt;<b>as_string</b>()</dt> 
<dd>Returns the header as a single string.</dd> 
<dt>$obj-&gt;<b>cleanup</b>()</dt> 
<dd>Remove any header line that, other than the tag, only contains whitespace</dd> 
<dt>$obj-&gt;<b>combine</b>( $tag [, $with] )</dt> 
<dd>Combine all instances of $tag into one. The lines will be joined together $with, or a single space if not given. The new item will be positioned in the header where the first instance was, all other instances of $tag will be removed.</dd> 
<dt>$obj-&gt;<b>count</b>($tag)</dt> 
<dd>Returns the number of times the given atg appears in the header</dd> 
<dt>$obj-&gt;<b>delete</b>( $tag [, $index ] )</dt> 
<dd>Delete a tag from the header. If an $index id is given, then the Nth instance of the tag will be removed. If no $index is given, then all instances of tag will be removed.</dd> 
<dt>$obj-&gt;<b>fold</b>( [$length] )</dt> 
<dd>Fold the header. If $length is not given, then &quot;Mail::Header&quot; uses the following rules to determine what length to fold a line.</dd> 
<dt>$obj-&gt;<b>get</b>( $tag [, $index] )</dt> 
<dd>Get the text from a line. If an $index is given, then the text of the Nth instance will be returned. If it is not given the return value depends on the context in which &quot;get&quot; was called. In an array context a list of all the text from all the instances of the $tag will be returned. In a scalar context the text for the first instance will be returned. <p>The lines are unfolded, but still terminated with a new-line (see &quot;chomp&quot;)</p> </dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Print the header to the given file descriptor, or &quot;STDOUT&quot; if no file descriptor is given.</dd> 
<dt>$obj-&gt;<b>replace</b>( $tag, $line [, $index ] )</dt> 
<dd>Replace a line in the header. If $tag is &quot;undef&quot; the tag will be extracted from the beginning of the given line. If $index is given the new line will replace the Nth instance of that tag, otherwise the first instance of the tag is replaced. If the tag does not appear in the header then a new line will be appended to the header.</dd> 
<dt>$obj-&gt;<b>tags</b>()</dt> 
<dd>Returns an array of all the tags that exist in the header. Each tag will only appear in the list once. The order of the tags is not specified.</dd> 
<dt>$obj-&gt;<b>unfold</b>( [$tag] )</dt> 
<dd>Unfold all instances of the given tag so that they do not spread across multiple lines. If $tag is not given then all lines are unfolded. <p>The unfolding process is wrong but (for compatibility reasons) will not be repaired: only one blank at the start of the line should be removed, not all of them.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
