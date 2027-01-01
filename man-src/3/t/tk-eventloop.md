---
title: "Tk::Eventloop(3)"
name: "tk-eventloop"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-eventloop/"
description: "Tk::Event – ToolKit for Events"
---

<p>Tk::Event – ToolKit for Events</p> <h2>SYNOPSIS</h2>
<pre><code> use Tk::Event;
 Tk::Event-&gt;fileevent(\*FH, 'readable' =&gt; callback);
 Tk::Event-&gt;lineavail(\*FH, callback);
 use Tk::Event::Signal qw(INT);
 $SIG{'INT'} = callback;
 use Tk::Event::process;
 Tk::Event-&gt;proc($pid, callback);
 QueueEvent(callback [, position])</code></pre><h2>DESCRIPTION</h2>
<p>That is better than nothing but still hard to use. Most scripts want higher level result (a line, a &quot;block&quot; of data etc.)</p>
<p>So it has occured to me that we could use new-ish TIEHANDLE thus:</p>

<pre> my $obj = tie SOMEHANDLE,Tk::Event::IO;
 
 while (&lt;SOMEHANDLE&gt;)
  {
  }
</pre>
<p>Then the READLINE routine registers a callback and looks something like:</p>

<pre> sub READLINE
  {
   my $obj = shift;
   Event-&gt;io(*$obj,'readable',sub { sysread(*$obj,${*$obj},1,length(${*$obj}) });
   my $pos;
   while (($pos = index(${*$obj},$/) &lt; 0)
    {
     DoOneEvent();
    }
   Event-&gt;io(*$obj,'readable',''); # unregister
   $pos += length($/);
   my $result = substr(${*$obj},0,$pos);
   substr(${*$obj},0,$pos) = '';
   return $result;
  }
</pre>
<p>This is using the scalar part of the glob representing the _inner_ IO as a buffer in which to accumulate chars.</p>
