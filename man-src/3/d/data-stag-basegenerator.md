---
title: "Data::Stag::BaseGenerator(3)"
name: "data-stag-basegenerator"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-stag-basegenerator/"
description: "Data::Stag::BaseGenerator – This is the base class for all parsers and event generators"
---

<pre>  Data::Stag::BaseGenerator     - base class for parsers and other event generators
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # writing the parser
  package MyParser;
  use base qw(Data::Stag::BaseGenerator);
  
  sub parse_fh {
    my ($self, $fh) = shift;
    my $lnum = 0;
    $self-&gt;start_event('data');
    while (&lt;$fh&gt;) {
      ++$lnum;
      $self-&gt;line_no($lnum);
      # do stuff
      $self-&gt;start_event('foo');
      # ...
      $self-&gt;event(blah=&gt;5);
      #
      if (/incorrect_line/) {
         $self-&gt;parse_err('line not in correct format');
      }
      # ...
      $self-&gt;end_event('foo');
    }
    $self-&gt;pop_stack_to_depth(0);
  }
  1;
  # using the parser
  my $p = MyParser-&gt;new;
  my $h = MyHandler-&gt;new; # see Data::Stag::BaseHandler
  my $eh = Data::Stag-&gt;makehandler;
  $p-&gt;handler($h);
  $p-&gt;errhandler($eh);
  $p-&gt;parse($file);
  # result tree
  print $h-&gt;stag-&gt;xml;
  # write parse errs on standard err
  printf \*STDERR $p-&gt;errhandler-&gt;stag-&gt;xml;
  # using the parser from the command line
  unix&gt; stag-parse.pl -p MyParser -w xml -e err.xml &gt; out.xml
  # using the parser from the command line via intermediate handler
  unix&gt; stag-handle.pl -p MyParser -m MyHandler -w xml -e err.xml &gt; out.xml</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for all parsers and event generators</p>
<p>parsers/generators take some input (usually a filehandle, but a generator could be a socket listener, for example) and fire stag events</p>
<p>stag events are</p>
<dl> 
<dt>start_event NODENAME</dt> 
 
<dt>evbody DATA</dt> 
 
<dt>end_event NODENAME {optional}</dt> 
 
<dt>event NODENAME DATA</dt> 

</dl>
<p>These events can be nested/hierarchical</p>
<p>If uncaught, these events are stacked into a stag tree, which can be written as xml or one of the other stag formats</p>
<p>specialised handlers can be written to catch the events your parser throws</p>
<p>For example, you may wish to write a pod parser that generates nested events like this:</p>

<pre>  &lt;pod&gt;
   &lt;section&gt;
     &lt;type&gt;head1&lt;/type&gt;
     &lt;name&gt;NAME&lt;/name&gt;
     &lt;text&gt;Data::Stag - Structured Tags datastructures&lt;/text&gt;
   &lt;/section&gt;
   ...
  &lt;/pod&gt;
</pre>
<p>(see the source for Data::Stag::PodParser for details)</p>
<p>You can write handlers that take the pod-xml and generate something - for example HTML</p>
<p>parsers may encounter unexpected things along the way - they may throw an exception, and fall over - or they may choose to fire an error event. by default, error event streams are diverted to STDERR. You can create your own error handlers</p> <h2>PUBLIC METHODS</h2>
<p><i>new</i></p>

<pre>       Title: new
        Args: 
      Return: L&lt;Data::Stag::BaseGenerator&gt;
     Example:
</pre>
<p>CONSTRUCTOR</p>
<p><i>handler</i></p>

<pre>       Title: handler
    Function: GET/SET ACCESSOR METHOD
        Args: handler L&lt;Data::Stag::BaseHandler&gt; optional
      Return: L&lt;Data::Stag::BaseHandler&gt;
     Example: $p-&gt;handler(MyHandler-&gt;new);
</pre>
<p>each parser has a handler - all events generated are passed onto the handler; the default handler simply sits there collecting events</p>
<p><i>errhandler</i></p>

<pre>       Title: errhandler
    Function: GET/SET ACCESSOR METHOD
        Args: handler L&lt;Data::Stag::BaseHandler&gt; optional
      Return: L&lt;Data::Stag::BaseHandler&gt;
     Example: $p-&gt;errhandler(Data::Stag-&gt;makehandler);
</pre>
<p>each parser has an error handler - if the parser encounters things it does not expect, it can pass errors to the errorhandler</p>
<p>if no errorhandler is set, an XML event handler that writes to STDERR is used</p>
<p><i>cache_errors</i></p>

<pre>       Title: cache_errors
        Args: 
      Return: 
     Example: $p-&gt;cache_errors
</pre>
<p>If this is called, all errors will be cached rather than written to STDERR</p>
<p>The error list can be accessed like this</p>

<pre>  $p-&gt;parse($fn);
  @errs = $p-&gt;errhandler-&gt;stag-&gt;get_error;
</pre> <h3>parse</h3>
<pre>  Example - $parser-&gt;parse($file1, $file2);
  Returns - 
  Args    - filenames str-LIST
</pre>
<p>parses a file</p> <h3>parse</h3>
<pre>  Example - $parser-&gt;parse_fh($fh)
  Returns - 
  Args    - fh FILEHANDLE
</pre>
<p>parses an open filehandle</p> <h2>PROTECTED METHODS</h2>
<p>These methods are only of interest if you are making your own parser/generator class</p>
<dl> 
<dt>start_event NODENAME</dt> 
 
<dt>evbody DATA</dt> 
 
<dt>end_event NODENAME {optional}</dt> 
 
<dt>event NODENAME DATA</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Data::Stag Data::Stag::BaseHandler</p>
