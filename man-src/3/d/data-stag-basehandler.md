---
title: "Data::Stag::BaseHandler(3)"
name: "data-stag-basehandler"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stag-basehandler/"
description: "Data::Stag::BaseHandler – Default Simple Event Handler, other handlers inherit from this class"
---

<pre>  Data::Stag::BaseHandler     - Base class for writing tag stream handlers
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # EXAMPLE 1
  package MyPersonHandler;
  use base qw(Data::Stag::BaseHandler);
  # handler that prints &lt;person&gt; nodes as they are parsed;
  # after each &lt;person&gt; node is intercepted, it is discarded
  # (it does not go to form the final tree)
  sub e_person {
      my $self = shift;
      my $node = shift;
      printf "Person name:%s address:%s\n",
        $node-&gt;sget('name'), $node-&gt;sget('address');
      return;               # prune this from tree
  }
  1;
  
  # EXAMPLE 2
  package MyStatsHandler;
  use base qw(Data::Stag::BaseHandler);
  # handler that modifies tree as it goes
  # changes &lt;measurement&gt;&lt;unit&gt;inch&lt;/unit&gt;&lt;quantity&gt;10&lt;/quantity&gt;&lt;/measurement&gt;
  # to      &lt;measurement&gt;&lt;unit&gt;cm&lt;/unit&gt;&lt;quantity&gt;25&lt;/quantity&gt;&lt;/measurement&gt;
  sub e_measurement {
      my $self = shift;
      my $node = shift;
      if ($node-&gt;sget('unit') eq 'inch') {
          $node-&gt;set('unit', 'cm');
          $node-&gt;set('quantity', $node-&gt;get('quantity') * 2.5);
      }
      return $node;     # replace &lt;measurement&gt; with new data in result tree
  }
  1;
  
  # Using the handlers
  my $handler = MyHandler-&gt;new;
  my $stag = Data::Stag-&gt;parse(-fh=&gt;$fh, -handler=&gt;$handler);
  # Using a handler from the command line:
  unix&gt; stag-handle.pl -m MyHandler input.xml &gt; post-processed.xml</code></pre><h2>DESCRIPTION</h2>
<p>Default Simple Event Handler, other handlers inherit from this class</p>
<p>See also Data::Stag and Data::Stag::BaseGenerator</p>
<p>Stag has an event-handling architecture; parsers or generators <b>generate</b> or <b>fire</b> events. Events can be hierarchical/nested, just like stag nodes. These events are caught by handlers. By default, uncaught events stack to form stag trees.</p>
<p>Stag has built in parsers for parsing xml, sxpr and itext data. You can construct your own parsers for dealing with your own formats specific to your own data; these should inherit from Data::Stag::BaseGenerator</p>
<p>Stag also has built in handlers for these formats. You can construct your own - either as modules that inherit from this one, or as hashes of anonymous subroutines.</p>
<p>If you wish to write your own handler that writes out to another format, you may wish to inherit from Data::Stag::Writer</p> <h3>CATCHING EVENTS</h3>
<p>This class catches Data::Stag node events (start, end and body) and allows the subclassing module to intercept these. Unintercepted events get pushed into a tree. The final tree is returned at the end of a <b>parse()</b> call</p>
<p>This class can take SAX events and turn them into simple Data::Stag events</p>
<p>the events recognised are</p>

<pre>  start_event(node-name)
  evbody(node-data)
  end_event(node-name)
</pre>
<p>and also</p>

<pre>  event(node-name, node-data|[nodes])
</pre>
<p>which is just a wrapper for the other events</p>
<p>you can either intercept these methods; or you can define methods</p>

<pre>  s_&lt;element_name&gt;
  e_&lt;element_name&gt;
</pre>
<p>that get called on the start/end of an event; you can dynamically change the structure of the tree by returning nodes from these methods.</p>

<pre>  # the follow handler prunes &lt;foo&gt; nodes from the tree, and writes
  # out data from the &lt;person&gt; node
  # when parsing large datasets, it can be a good idea to prune nodes
  # from the tree, so the result tree of the parse is not too big
  my $h = Data::Stag-&gt;makehandler( foo =&gt; 0,
                                   person =&gt; sub {
                                       my $self = shift;
                                       my $node = shift;
                                       printf &quot;Person name:%s address:%s\n&quot;,
                                         $node-&gt;sget('name'), $node-&gt;sget('address');
                                       return;
                                   });
  my $parser = MyParser-&gt;new;
  $parser-&gt;handler($h);
  $parser-&gt;parse(-fh=&gt;$fh);
  my $result_tree = $h-&gt;stag;
</pre> <h2>PUBLIC METHODS -</h2>
<p><i>new</i></p>

<pre>       Title: new
        Args: 
      Return: L&lt;Data::Stag::BaseHandler&gt;
     Example:
</pre>
<p>returns the tree that was built from all uncaught events</p>
<p><i>tree (stag)</i></p>

<pre>       Title: tree
     Synonym: stag
        Args: 
      Return: L&lt;Data::Stag&gt;
     Example: print $parser-&gt;handler-&gt;tree-&gt;xml;
</pre>
<p>returns the tree that was built from all uncaught events</p> <h2>CAUGHT EVENTS</h2>
<p>A Data::Stag::BaseGenerator class will generate events by calling the following methods on this class:</p>
<dl> 
<dt>start_event NODENAME</dt> 
 
<dt>evbody DATA</dt> 
 
<dt>end_event NODENAME {optional}</dt> 
 
<dt>event NODENAME DATA</dt> 

</dl>
<p>These events can be nested/hierarchical</p>
<p>If uncaught, these events are stacked into a stag tree, which can be written as xml or one of the other stag formats</p> <h2>PROTECTED METHODS -</h2>
<p><i>s_*</i></p>

<pre>        Args: handler L&lt;Data::Stag::BaseHandler&gt;
      Return: 
     Example:
</pre>
<p>autogenerated method - called by the parser when ever it starts a node; * matches the node name</p>
<p>override this class providing the name of the node you wish to intercept</p>
<p><i>e_*</i></p>

<pre>        Args: handler L&lt;Data::Stag::BaseHandler&gt;, node L&lt;Data::Stag&gt;
      Return: node L&lt;Data::Stag&gt;
     Example:
</pre>
<p>autogenerated method - called by the parser when ever it ends a node; * matches the node name</p>
<p>override this class providing the name of the node you wish to intercept</p>
<p><i>CONSUMES</i></p>
<p>define this in your handler class to make explicit the list of node names that your parser consumes; this is then used if your handler is placed in a chain</p>

<pre>  package MyHandler;
  use base qw(Data::Stag::BaseHandler);
  sub CONSUMES {qw(person city)}
  sub e_person {....}
  sub e_city   {....}
</pre>
<p><i>depth</i></p>

<pre>       Title: depth
        Args: 
      Return: depth int
     Example:
</pre>
<p>depth of the nested event tree</p>
<p><i>up</i></p>

<pre>       Title: up
        Args: dist int
      Return: node stag
     Example: $stag-&gt;up(-2);
</pre>
<p>when called when intercepting a node &lt;foo&gt;, this will look <b>dist</b> up the tree to find the container node</p>
<p>For example, if our data contains the node &lt;blah&gt; below:</p>

<pre>  &lt;blah&gt;
    &lt;foo&gt;
      &lt;a&gt;1&lt;/b&gt;
    &lt;/foo&gt;
    &lt;foo&gt;
      &lt;a&gt;2&lt;/b&gt;
    &lt;/foo&gt;
  &lt;/blah&gt;
    # and we have the following code:
    $h = Data::Stag-&gt;makehandler(foo=&gt;sub {
                                           my ($self, $foo) = @_;
                                           print $foo-&gt;up(1)-&gt;xml;
                                           return});
</pre>
<p>The &lt;foo&gt; handler will be called twice; it will print the structure of the containing &lt;blah&gt; node, but the first time round, the &lt;blah&gt; node will not be complete</p>
<p><i>up_to</i></p>

<pre>       Title: up_to
        Args: nodename str
      Return: node stag
     Example: $stag-&gt;up_to('blah');
</pre>
<p>Similar to <b>up()</b>, but it will go up the container event nodes until it finds one with the matching name</p>
