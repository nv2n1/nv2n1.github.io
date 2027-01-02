---
title: "Gedcom::Item(3)"
name: "gedcom-item"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gedcom-item/"
description: "Gedcom::Item – a base class for Gedcom::Grammar and Gedcom::Record"
---

<p>Gedcom::Item – a base class for Gedcom::Grammar and Gedcom::Record</p>
<p>Version 1.22 - 15th November 2019</p> <h2>SYNOPSIS</h2>
<pre><code>  use Gedcom::Record;
  $item-&gt;{grammar} = Gedcom::Grammar-&gt;new(file     =&gt; $item-&gt;{grammar_file},
                                          callback =&gt; $item-&gt;{callback});
  my $c = $item-&gt;copy;
  $item-&gt;read if $item-&gt;{file};
  $item-&gt;add_items($rec);
  while (my $next = $item-&gt;next_item($item))
  my $line = $item-&gt;next_line;
  my $line = $item-&gt;next_text_line;
  $item-&gt;write($fh, $level, $flush);
  $item-&gt;write_xml($fh, $level);
  $item-&gt;print;
  my $item  = $item-&gt;get_item("CHIL", 2);
  my @items = $item-&gt;get_item("CHIL");
  my $parent = $item-&gt;parent;
  my $success = $item-&gt;delete;
  $item-&gt;delete_item($sub_item);
  my $v = $item-&gt;level;
  $item-&gt;level(1);
  my $v = $item-&gt;xref;
  my $v = $item-&gt;tag;
  my $v = $item-&gt;value;
  my $v = $item-&gt;pointer;
  my $v = $item-&gt;min;
  my $v = $item-&gt;max;
  my $v = $item-&gt;gedcom;
  my $v = $item-&gt;file;
  my $v = $item-&gt;line;
  my $v = $item-&gt;full_value;
  my $sub_items = $item-&gt;_items;
  my @sub_items = $item-&gt;items;
  $item-&gt;delete_items;</code></pre><h2>DESCRIPTION</h2>
<p>A selection of subroutines to handle items in a GEDCOM file.</p> <h2>HASH MEMBERS</h2>
<p>Some of the more important hash members are:</p> <h3>$item-&gt;{level}</h3>
<p>The level of the item.</p> <h3>$item-&gt;{xref}</h3>
<p>The cross reference, either hard or soft.</p> <h3>$item-&gt;{tag}</h3>
<p>The name of the tag.</p> <h3>$item-&gt;{value}</h3>
<p>The value of the item.</p> <h3>$item-&gt;{pointer}</h3>
<p>True iff the value is a pointer to another item.</p> <h3>$item-&gt;{min}</h3>
<p>The minimum number of items allowed.</p> <h3>$item-&gt;{max}</h3>
<p>The maximum number of items allowed.</p> <h3>$item-&gt;{gedcom}</h3>
<p>The top level Gedcom object.</p> <h3>$item-&gt;{file}</h3>
<p>The file from which this object was read, if any.</p> <h3>$item-&gt;{line}</h3>
<p>The line number from which this object was read, if any.</p> <h3>$item-&gt;{items}</h3>
<p>Array of all sub-items of this item.</p>
<p>It should not be necessary to access these hash members directly.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $item-&gt;{grammar} = Gedcom::Grammar-&gt;new(file     =&gt; $item-&gt;{grammar_file},
                                          callback =&gt; $item-&gt;{callback});
</pre>
<p>Create a new object.</p>
<p>If file is supplied, it is the name of a file to read.</p>
<p>If callback is supplied, it is a subroutine reference which is called at various times while the file is being read.</p>
<p>The subroutine takes five parameters: <br/> $title: A title <br/> $txt1: One text message <br/> $txt2: A secondary text message <br/> $current: A count of how far through the file we are <br/> $total: The extent of the file</p>
<p>The subroutine should return true iff the file should continue to be read.</p> <h3>copy</h3>
<pre>  my $c = $item-&gt;copy;
</pre>
<p>Make a copy of the object. The sub-items are copied too.</p> <h3>read</h3>
<pre>  $item-&gt;read if $item-&gt;{file};
</pre>
<p>Read a file into the object. Called by the constructor.</p> <h3>add_items</h3>
<pre>  $item-&gt;add_items($rec);
</pre>
<p>Read in the sub-items of a item.</p> <h3>next_item</h3>
<pre>  while (my $next = $item-&gt;next_item($item))
</pre>
<p>Read the next item from a file. Return the item or false if it cannot be read.</p> <h3>next_line</h3>
<pre>  my $line = $item-&gt;next_line;
</pre>
<p>Read the next line from the file, and return it or false.</p> <h3>next_text_line</h3>
<pre>  my $line = $item-&gt;next_text_line;
</pre>
<p>Read the next line of text from the file, and return it or false.</p> <h3>write</h3>
<pre>  $item-&gt;write($fh, $level, $flush);
</pre>
<p>Write the item to a FileHandle.</p>
<p>The subroutine takes three parameters: <br/> $fh: The FileHandle to which to write <br/> $level: The level of the item <br/> $flush: Whether or not to indent the GEDCOM output according to the level</p> <h3>write_xml</h3>
<pre>  $item-&gt;write_xml($fh, $level);
</pre>
<p>Write the item to a FileHandle as XML.</p>
<p>The subroutine takes two parameters: <br/> $fh: The FileHandle to which to write <br/> $level: The level of the item</p>
<p>Note that this function is experimental. Please read the warnings for <b>Gedcom::write_xml()</b>.</p> <h3>print</h3>
<pre>  $item-&gt;print;
</pre>
<p>Print the item. Used for debugging. (What? There are bugs?)</p> <h3>get_item</h3>
<pre>  my $item  = $item-&gt;get_item(&quot;CHIL&quot;, 2);
  my @items = $item-&gt;get_items(&quot;CHIL&quot;);
</pre>
<p>Get specific sub-items from the item.</p>
<p>The arguments are the name of the tag, and optionally the count, starting from one.</p>
<p>In scalar context, returns the sub-item, or undef if it doesn't exist. In array context, returns all sub-items matching the specified tag.</p> <h3>get_child</h3>
<p>NOTE - This function is deprecated - use get_item instead</p>

<pre>  my $child = get_child(&quot;CHIL2&quot;);
</pre>
<p>Get a specific child item from the item.</p>
<p>The argument contains the name of the tag, and optionally the count, starting from one. The regular expression to generate the tag and the count is:</p>

<pre>  my ($tag, $count) = $t =~ /^_?(\w+?)(\d*)$/
</pre>
<p>Returns the child item, or undef if it doesn't exist</p> <h3>get_children</h3>
<p>NOTE - This function is deprecated - use get_item instead</p>

<pre>  my @children = get_children(&quot;CHIL&quot;);
</pre> <h3>parent</h3>
<pre>  my $parent = $item-&gt;parent;
</pre>
<p>Returns the parent of the item or undef if there is none.</p>
<p>Note that this is an expensive function. A child does not know who its parent is, and so this function searches through all items looking for one with the appropriate child.</p> <h3>delete</h3>
<pre>  my $success = $item-&gt;delete;
</pre>
<p>Deletes the item.</p>
<p>Note that this is an expensive function. It use <b>parent()</b> described above. It is better to use $parent-&gt;delete_item($child), assuming that you know $parent.</p>
<p>Note too that this function calls <b>delete_item()</b>, so its caveats apply.</p> <h3>delete_item</h3>
<pre>  $item-&gt;delete_item($sub_item);
</pre>
<p>Delete the specified sub-item from the item.</p>
<p>Note that this function doesn't do any housekeeping. It is up to you to ensure that you don't leave any dangling pointers.</p> <h3>Access functions</h3>
<pre>  my $v = $item-&gt;level;
  $item-&gt;level(1);
  my $v = $item-&gt;xref;
  my $v = $item-&gt;tag;
  my $v = $item-&gt;value;
  my $v = $item-&gt;pointer;
  my $v = $item-&gt;min;
  my $v = $item-&gt;max;
  my $v = $item-&gt;gedcom;
  my $v = $item-&gt;file;
  my $v = $item-&gt;line;
</pre>
<p>Return the eponymous hash element. If a value if passed into the function, the element is first assigned that value.</p> <h3>full_value</h3>
<pre>  my $v = $item-&gt;full_value;
</pre>
<p>Return the value of the item including all CONT and CONC lines. This is probably what you want most of the time, and is the function called by default from other functions that return values. If, for some reason, you want to process CONT and CONC items yourself, you will need to use the <b>value()</b> function and probably the <b>items()</b> function.</p> <h3>_items</h3>
<pre>  my $sub_items = $item-&gt;_items;
</pre>
<p>Return a reference to a list of all the sub-items, reading them from the GEDCOM file if they have not already been read.</p>
<p>It should not be necessary to use this function. See <b>items()</b>.</p> <h3>items</h3>
<pre>  my @sub_items = $item-&gt;items;
</pre>
<p>Return a list of all the sub-items, reading them from the GEDCOM file if they have not already been read.</p>
<p>In general it should not be necessary to use this function. The sub-items will usually be accessed by name. This function is only necessary if the ordering of the different items is important. This is very rare, but is needed for example, when processing CONT and CONC items.</p> <h3>delete_items</h3>
<pre>  $item-&gt;delete_items;
</pre>
<p>Delete all the sub-items, allowing the memory to be reused. If the sub-items are required again, they will be reread.</p>
<p>It should not be necessary to use this function unless you are using read_only mode and need to reclaim your memory.</p>
