---
title: "App::Sqitch::Plan::Line(3)"
name: "app-sqitch-plan-line"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-plan-line/"
description: "App::Sqitch::Plan::Line – Sqitch deployment plan line"
---

<p>App::Sqitch::Plan::Line - Sqitch deployment plan line</p> <h2>Synopsis</h2>
<pre><code>  my $plan = App::Sqitch::Plan-&gt;new( sqitch =&gt; $sqitch );
  for my $line ($plan-&gt;lines) {
      say $line-&gt;as_string;
  }</code></pre><h2>Description</h2>
<p>An App::Sqitch::Plan::Line represents a single line from a Sqitch plan file. Each object managed by an App::Sqitch::Plan object is derived from this class. This is actually an abstract base class. See App::Sqitch::Plan::Change, App::Sqitch::Plan::Tag, and App::Sqitch::Plan::Blank for concrete subclasses.</p> <h2>Interface</h2> <h3>Constructors</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $plan = App::Sqitch::Plan::Line-&gt;new(%params);
</pre>
<p>Instantiates and returns a App::Sqitch::Plan::Line object. Parameters:</p>
<dl> 
<dt>&quot;plan&quot;</dt> 
<dd>The App::Sqitch::Plan object with which the line is associated.</dd> 
<dt>&quot;name&quot;</dt> 
<dd>The name of the line. Should be empty for blank lines. Tags names should not include the leading &quot;@&quot;.</dd> 
<dt>&quot;lspace&quot;</dt> 
<dd>The white space from the beginning of the line, if any.</dd> 
<dt>&quot;lopspace&quot;</dt> 
<dd>The white space to the left of the operator, if any.</dd> 
<dt>&quot;operator&quot;</dt> 
<dd>An operator, if any.</dd> 
<dt>&quot;ropspace&quot;</dt> 
<dd>The white space to the right of the operator, if any.</dd> 
<dt>&quot;rspace&quot;</dt> 
<dd>The white space after the name until the end of the line or the start of a note.</dd> 
<dt>&quot;note&quot;</dt> 
<dd>A note. Does not include the leading &quot;#&quot;, but does include any white space immediate after the &quot;#&quot; when the plan file is parsed.</dd>
</dl> <h3>Accessors</h3>
<p><i>&quot;plan&quot;</i><i></i></p>

<pre>  my $plan = $line-&gt;plan;
</pre>
<p>Returns the plan object with which the line object is associated.</p>
<p><i>&quot;name&quot;</i><i></i></p>

<pre>  my $name = $line-&gt;name;
</pre>
<p>Returns the name of the line. Returns an empty string if there is no name.</p>
<p><i>&quot;lspace&quot;</i><i></i></p>

<pre>  my $lspace = $line-&gt;lspace.
</pre>
<p>Returns the white space from the beginning of the line, if any.</p>
<p><i>&quot;rspace&quot;</i><i></i></p>

<pre>  my $rspace = $line-&gt;rspace.
</pre>
<p>Returns the white space after the name until the end of the line or the start of a note.</p>
<p><i>&quot;note&quot;</i><i></i></p>

<pre>  my $note = $line-&gt;note.
</pre>
<p>Returns the note. Does not include the leading &quot;#&quot;, but does include any white space immediate after the &quot;#&quot; when the plan file is parsed. Returns the empty string if there is no note.</p> <h3>Instance Methods</h3>
<p><i>&quot;format_name&quot;</i><i></i></p>

<pre>  my $formatted_name = $line-&gt;format_name;
</pre>
<p>Returns the name of the line properly formatted for output. For tags, it's the name with a leading &quot;@&quot;. For all other lines, it is simply the name.</p>
<p><i>&quot;format_operator&quot;</i><i></i></p>

<pre>  my $formatted_operator = $line-&gt;format_operator;
</pre>
<p>Returns the formatted representation of the operator. This is just the operator an its associated white space. If neither the operator nor its white space exists, an empty string is returned. Used internally by as_string().</p>
<p><i>&quot;format_content&quot;</i><i></i></p>

<pre>  my $formatted_content $line-&gt;format_content;
</pre>
<p>Formats and returns the main content of the line. This consists of an operator and its associated white space, if any, followed by the formatted name.</p>
<p><i>&quot;format_note&quot;</i><i></i></p>

<pre>  my $note = $line-&gt;format_note;
</pre>
<p>Returns the note formatted for output. That is, with a leading &quot;#&quot; and newlines encoded.</p>
<p><i>&quot;as_string&quot;</i><i></i></p>

<pre>  my $string = $line-&gt;as_string;
</pre>
<p>Returns the full stringification of the line, suitable for output to a plan file.</p>
<p><i>&quot;request_note&quot;</i><i></i></p>

<pre>  my $note = $line-&gt;request_note( for =&gt; 'add' );
</pre>
<p>Request the note from the user. Pass in the name of the command for which the note is requested via the &quot;for&quot; parameter. If there is a note, it is simply returned. Otherwise, an editor will be launched and the user asked to write one. Once the editor exits, the note will be retrieved from the file, saved, and returned. If no note was written, an exception will be thrown with an &quot;exitval&quot; of 1.</p>
<p><i>&quot;note_prompt&quot;</i><i></i></p>

<pre>  my $prompt = $line-&gt;note_prompt( for =&gt; 'tag' );
</pre>
<p>Returns a localized string for use in the temporary file created by request_note(). Pass in the name of the command for which to prompt via the &quot;for&quot; parameter.</p> <h2>See Also</h2>
<dl> 
<dt>App::Sqitch::Plan</dt> 
<dd>Class representing a plan.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
