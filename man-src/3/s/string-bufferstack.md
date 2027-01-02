---
title: "String::BufferStack(3)"
name: "string-bufferstack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-bufferstack/"
description: "String::BufferStack – Nested buffers for templating systems"
---

<p>String::BufferStack – Nested buffers for templating systems</p> <h2>SYNOPSIS</h2>
<pre><code>  my $stack = String::BufferStack-&gt;new;
  $stack-&gt;push( filter =&gt; sub {return uc shift} );
  $stack-&gt;append("content");
  $stack-&gt;flush_output;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;String::BufferStack&quot; provides a framework for storing nested buffers. By default, all of the buffers flow directly to the output method, but individual levels of the stack can apply filters, or store their output in a scalar reference.</p> <h2>METHODS</h2> <h3>new PARAMHASH</h3>
<p>Creates a new buffer stack and returns it. Possible arguments include:</p>
<dl> 
<dt>prealoc</dt> 
<dd>Preallocate this many bytes in the output buffer. This can reduce reallocations, and thus speed up appends.</dd> 
<dt>out_method</dt> 
<dd>The method to call when output trickles down to the bottom-most buffer and is flushed via flush_output. The default &quot;out_method&quot; prints the content to &quot;STDOUT&quot;. This method will always be called with non-undef, non-zero length content.</dd> 
<dt>use_length</dt> 
<dd>Calculate length of each buffer as it is built. This imposes a significant runtime cost, so should be avoided if at all possible. Defaults to off.</dd>
</dl> <h3>push PARAMHASH</h3>
<p>Pushes a new frame onto the buffer stack. By default, the output from this new frame connects to the input of the previous frame. There are a number of possible options:</p>
<dl> 
<dt>buffer</dt> 
<dd>A string reference, into which the output from this stack frame will appear. By default, this is the input buffer of the previous frame.</dd> 
<dt>private</dt> 
<dd>If a true value is passed for &quot;private&quot;, it creates a private string reference, and uses that as the buffer -- this is purely for convenience. That is, the following blocks are equivilent:  <pre>  my $buffer = &quot;&quot;;
  $stack-&gt;push( buffer =&gt; \$buffer );
  # ...
  $stack-&gt;pop;
  print $buffer;
  $stack-&gt;push( private =&gt; 1 );
  # ...
  print $stack-&gt;pop;
    </pre> </dd> 
<dt>pre_append</dt> 
<dd>A callback, which will be called with a reference to the &quot;String::BufferStack&quot; object, and the arguments to append, whenever this stack frame has anything appended to the input buffer, directly or indirectly. <p>Within the context of the pre-append callback, &quot;append&quot;, &quot;direct_append&quot;, and &quot;set_pre_append&quot; function on the frame the pre-append is attached to, not the topmost trame. Using &quot;append&quot; within the pre-append callback is not suggested; use &quot;direct_append&quot; instead. &quot;set_pre_append&quot; can be used to alter or remove the pre-append callback itself -- this is not uncommon, in the case where the first append is the only one which needs be watched for, for instance.</p> </dd> 
<dt>filter</dt> 
<dd>A callback, used to process data which is appended to the stack frame. By default, filters are lazy, being called only when a frame is popped. They can be forced at any time by calling &quot;flush_filters&quot;, however.</dd>
</dl> <h3>depth</h3>
<p>Returns the current depth of the stack. This starts at 0, when no frames have been pushed, and increases by one for each frame pushed.</p> <h3>append STRING [, STRING, ...]</h3>
<p>Appends the given strings to the input side of the topmost buffer. This will call all pre-append hooks attached to it, as well. Note that if the frame has a filter, the filter will not immediately run, but will be delayed until the frame is &quot;pop&quot;'d, or &quot;flush_filters&quot; is called.</p>
<p>When called with no frames on the stack, appends the stringins directly to the &quot;output_buffer&quot;.</p> <h3>direct_append STRING [, STRING, ...]</h3>
<p>Similar to &quot;append&quot;, but appends the strings to the output side of the frame, skipping pre-append callbacks and filters.</p>
<p>When called with no frames on the stack, appends the strings directly to the &quot;output_buffer&quot;.</p> <h3>pop</h3>
<p>Removes the topmost frame on the stack, flushing the topmost filters in the process. Returns the output buffer of the frame -- note that this may not contain only strings appended in the current frame, but also those from before, as a speed optimization. That is:</p>

<pre>   $stack-&gt;append(&quot;one&quot;);
   $stack-&gt;push;
   $stack-&gt;append(&quot; two&quot;);
   $stack-&gt;pop;   # returns &quot;one two&quot;
</pre>
<p>This operation is a no-op if there are no frames on the stack.</p> <h3>set_pre_append CALLBACK</h3>
<p>Alters the pre-append callback on the topmost frame. The callback will be called before text is appended to the input buffer of the frame, and will be passed the &quot;String::BufferStack&quot; and the arguments to &quot;append&quot;.</p> <h3>set_filter FILTER</h3>
<p>Alters the filter on the topmost frame. Doing this flushes the filters on the topmost frame.</p> <h3>filter</h3>
<p>Filters the topmost stack frame, if it has outstanding unfiltered data. This will propagate content to lower frames, possibly calling their pre-append hooks.</p> <h3>flush</h3>
<p>If there are no frames on the stack, calls &quot;flush_output&quot;. Otherwise, calls &quot;flush_filters&quot;.</p> <h3>flush_filters</h3>
<p>Flushes all filters. This does not flush output from the output buffer; see &quot;flush_output&quot;.</p> <h3>buffer</h3>
<p>Returns the contents of the output buffer of the topmost frame; if there are no frames, returns the output buffer.</p> <h3>buffer_ref</h3>
<p>Returns a reference to the output buffer of the topmost frame; if there are no frames, returns a reference to the output buffer. Note that adjusting this skips pre-append and filter hooks.</p> <h3>length</h3>
<p>If &quot;use_length&quot; was enabled in the buffer stack's constructor, returns the number of characters appended to the current frame; if there are no frames, returns the length of the output buffer.</p>
<p>If &quot;use_length&quot; was not enabled, warns and returns 0.</p> <h3>flush_output</h3>
<p>Flushes all filters using &quot;flush_filters&quot;, then flushes output from the output buffer, using the configured &quot;out_method&quot;.</p> <h3>output_buffer</h3>
<p>Returns the pending output buffer, which sits below all existing frames.</p> <h3>output_buffer_ref</h3>
<p>Returns a reference to the pending output buffer, allowing you to modify it.</p> <h3>clear</h3>
<p>Clears <i>all</i> buffers in the stack, including the output buffer.</p> <h3>clear_top</h3>
<p>Clears the topmost buffer in the stack; if there are no frames on the stack, clears the output buffer.</p> <h3>out_method [CALLBACK]</h3>
<p>Gets or sets the output method callback, which is given content from the pending output buffer, which sits below all frames.</p> <h2>SEE ALSO</h2>
<p>Many concepts were originally taken from HTML::Mason's internal buffer stack.</p> <h2>AUTHORS</h2>
<p>Alex Vandiver &quot;alexmv@bestpractical.com&quot;</p> <h2>LICENSE</h2>
<p>Copyright 2008-2009, Best Practical Solutions.</p>
<p>This package is distributed under the same terms as Perl itself.</p>
