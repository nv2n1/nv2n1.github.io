---
title: "SVN::Notify::Filter(3)"
name: "svn-notify-filter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-notify-filter/"
description: "SVN::Notify::Filter – Create output filters for SVN::Notify"
---

<p>SVN::Notify::Filter - Create output filters for SVN::Notify</p> <h2>Synopsis</h2>
<pre><code>  package SVN::Notify::Filter::Textile;
  use Text::Textile ();
  sub log_message {
      my ($notifier, $lines) = @_;
      return $lines unless $notify-&gt;content_type eq 'text/html';
      return [ Text::Textile-&gt;new-&gt;process( join $/, @$lines ) ];
  }</code></pre><h2>Description</h2>
<p>This document covers the output filtering capabilities of SVN::Notify. Output filters are simply subroutines that modify content before SVN::Notify outputs it. The idea is to provide a simple interface for anyone to use to change the format of the messages that SVN::Notify creates. Filters are loaded by the &quot;filter&quot; parameter to &quot;new()&quot; or by the &quot;--filter&quot; option to the &quot;svnnotify&quot; command-line program.</p> <h3>A Quick Example</h3>
<p>The most common use for an output filter is to modify the format of log commit messages. Say that your developers write their commit messages in Markdown format, and you'd like it to be reformatted as HTML in the messages sent by SVN::Notify::HTML. To do so, just create a Perl module and put it somewhere in the Perl path. Something like this:</p>

<pre>  package SVN::Notify::Filter::Markdown;
  use strict;
  use Text::Markdown ();
  sub log_message {
      my ($notifier, $lines) = @_;
      return $lines unless $notify-&gt;content_type eq 'text/html';
      return [ Text::Markdown-&gt;new-&gt;markdown( join $/, @$lines ) ];
  }
</pre>
<p>Put this code in a file named <i>SVN/Notify/Filter/Markdown.pm</i> somewhere in your Perl's path. The way that SVN::Notify filters work is that you simply define a subroutine named for what you want to filter. The subroutine's first argument will always be the SVN::Notify object that's generating the notification message, and the second argument will always be the content to be filtered.</p>
<p>In this example, we wanted to filter the commit log message, so we just defined a subroutine named &quot;log_message()&quot; and, if the message will be HTML, passed the lines of the commit message to Text::Markdown to format, returning a new array reference. And that's all there is to writing SVN::Notify filters: Define a subroutine, process the second argument, and return a data structure in the same format as that argument (usually an array reference).</p>
<p>Now, to use this filter, just use the &quot;--filter&quot; option:</p>

<pre>  svnnotify -p &quot;$1&quot; -r &quot;$2&quot; --handler HTML --filter Markdown
</pre>
<p>SVN::Notify will assume that a filter option without &quot;::&quot; is in the SVN::Notify::Filter name space, and will load it accordingly. If you instead created your filter in some other name space, say &quot;My::Filter::Markdown&quot;, then you'd specify the full package name in the &quot;--filter&quot; option:</p>

<pre>  svnnotify -p &quot;$1&quot; -r &quot;$2&quot; --handler HTML --filter My::Filter::Markdown
</pre>
<p>And that's it! The filter modifies the contents of the log message before SVN::Notify::HTML spits it out.</p> <h3>The Details</h3>
<p>Writing SVN::Notify filters is easy. The name of each subroutine in a filter module determines what content it filters. The filter subroutines take two arguments: the SVN::Notify object that's creating the notification message, and the content to be filtered. They should return the filtered content in the same data structure as that in which it was passed. This makes it easy to change the output of SVN::Notify without the hassle of subclassing or sending patches to the maintainer.</p>
<p>The names of the filter subroutines and the types of their content arguments and return values are as follows, in the order in which they execute:</p>

<pre>  Sub Name     | Second Argument
  -------------+---------------------------------------------------------------
  pre_prepare  | undef
  recipients   | Array reference of email addresses.
  from         | String with sender address.
  subject      | String with the subject line.
  post_prepare | undef
  pre_execute  | undef
  headers      | Array reference of individual email headers lines.
  start_html   | An array of lines starting an SVN::Notify::HTML document.
  css          | An array of lines of CSS. Used only by SVN::Notify::HTML.
  start_body   | Array reference of lines at the start of the message body.
  metadata     | Array reference of lines of the metadata part of the message.
  log_message  | Array reference of lines of log message.
  file_lists   | Array reference of lines of file names. The first line will
               | be the type of change for the list, the next a simple line of
               | dashes, and each of the rest of the lines a file name.
  diff         | A file handle reference to the diff.
  end_body     | Array reference of lines at the end of the message body.
  post_execute | undef
</pre>
<p>Note that the data passed to the filters by SVN::Notify subclasses (SVN::Notify::HTML and SVN::Notify::HTML::ColorDiff) may be in a slightly different format than documented here. Consult the documentation for the relevant methods in those classes for details.</p>
<p>There are four special filter subroutines that are called at the beginning and at the end of the execution of the &quot;prepare()&quot; and &quot;execute()&quot; methods, named &quot;pre_prepare&quot;, &quot;post_prepare&quot;, &quot;pre_execute&quot;, and &quot;post_execute&quot;. No data is passed to them and their return values are ignored, but they are included to enable callbacks at the points at which they execute. If, for example, you wanted to set the value of the &quot;to&quot; attribute before SVN::Notify checks to make sure that there are recipients to whom to send an email, you'd want to do so in a &quot;pre_prepare&quot; filter.</p>
<p>The package name of the filter module can be anything you like; just pass it via the &quot;filter&quot; parameter, e.g., &quot;filter =&gt; [ 'My::Filter' ]&quot; (or &quot;--filter My::Filter&quot; on the command-line). If, however, it's in the &quot;SVN::Notify::Filter&quot; name space, you can just pass the last bit as the filter name, for example &quot;filter =&gt; [ 'NoSpam' ]&quot; (or &quot;--filter NoSpam&quot; on the command-line) for &quot;SVN::Notify::Filter::NoSpam&quot;.</p>
<p>The first argument to a filter subroutine is always the SVN::Notify object that's generating the message to be delivered. This is so that you can access its attributes for your own nefarious purposes in the filter, as in the first example below.</p>
<p>But more importantly -- and more hackerously -- you can add attributes to the SVN::Notify class from your filters. Just call &quot;SVN::Notify-&gt;register_attributes&quot; to do so, as in the final example below. below.</p> <h3>Examples</h3>
<p>First, see the &quot;Synopsis&quot; for an example that converts Textile-formatted log messages to HTML, and &quot;A Quick Example&quot; for a filter that converts a Markdown-formatted log message to HTML. If you format your log messages for Trac, just use the included SVN::Notify::Filter::Trac filter. There is also SVN::Notify::Filter::Markdown on CPAN, and maybe other filters as well.</p>
<p>But if you can't find anything that does what you want, here are some examples to get you started writing your own filters:</p>
<ul> <li>Map committers to senders <p>Map committer user names to email addresses using a lookup table. The &quot;from&quot; filter gets and returns a string representing the sender. Note how this example makes use of the SVN::Notify object to get the username of the committer:</p>  <pre>  package SVN::Notify::Filter::FromTable;
  my %committers = (
      'homer' =&gt; 'homer@simpson.com',
      'bart'  =&gt; 'bart@gmail.com',
      'marge' =&gt; 'marge@urbanmamas.com',
  );
  sub from {
      my ($notifier, $from) = @_;
      return $committers{ $notifier-&gt;user } || $from;
  }
    </pre> </li> <li>Add a recipient <p>Easily done from the command-line using &quot;--to&quot;, but hey, why not just filter it?</p>  <pre>  package SVN::Notify::Filter::Cc;
  sub recipients {
      my ($notifier, $recip) = @_;
      push @$recip, 'boss@example.com';
      return $recip;
  }
    </pre> </li> <li>Clean up the subject <p>Need to keep the subject line clean? Just modify the string and return it:</p>  <pre>  package SVN::Notify::Filter::FromTable;
  my $nasties = qr/\b(?:golly|shucks|darn)\b/i;
  sub subject {
      my ($notifier, $subject) = @_;
      $subject =~ s/$nasties/[elided]/g;
      return $subject;
  }
    </pre> </li> <li>Add an extra header <p>This emulates &quot;add_header&quot; to demonstrate header filtering. Maybe you have a special header that tells your spam filtering service to skip filtering for certain messages (not a good idea, but what the hell?):</p>  <pre>  package SVN::Notify::Filter::NoSpam;
  sub headers {
      my ($notifier, $headers) = @_;
      push @$headers, 'X-NotSpam: true';
      return $headers;
  }
    </pre> </li> <li>Uppercase meta data labels <p>Change the format of the commit meta data section of the message to uppercase all of the headers, so that &quot;Revision: 111&quot; becomes &quot;REVISION: 111&quot;:</p> <p>Note that this example also makes use of the &quot;content_type()&quot; method of SVN::Notify to determine whether or not to actually do the filtering. This prevents it from being applied to HTML messages, where it likely wouldn't be able to do much.</p>  <pre>  package SVN::Notify::Filter::UpLabels;
  sub metadata {
      my ($notifier, $lines) = @_;
      return $lines unless $notify-&gt;content_type eq 'text/plain';
      s/([^:]+:)/uc $1/eg for @$lines;
      return $lines;
  }
    </pre> </li> <li>Wrap your log message <p>Log message filtering will probably be quite common, generally to reformat it (see, for example, the included SVN::Notify::Filter::Trac filter, as well as SVN::Notify::Filter::Markdown on CPAN). If the Markdown and Textile examples above are more than you need, here's a simple filter that reformats the log message so that paragraphs are wrapped.</p>  <pre>  package SVN::Notify::Filter::WrapMessage;
  use Text::Wrap ();
  sub log_message {
      my ($notifier, $lines) = @_;
      return [ Text::Wrap::wrap( '', '', @$lines ) ];
  }
    </pre> </li> <li>Remove leading &quot;trunk/&quot; from file names <p>Just to demonstrate how to filter file lists:</p>  <pre>  package SVN::Notify::Filter::StripTrunk;
  sub file_lists {
      my ($notifier, $lines) = @_;
      s{^(\s*)trunk/}{$1} for @$lines;
      return $lines;
  }
    </pre> </li> <li>Remove leading &quot;trunk/&quot; from file names in a diff <p>This one is a little more complicated because diff filters need to return a file handle. SVN::Notify tries to be as efficient with resources as it can, so it reads each line of the diff from the file handle one-at-a-time, processing and outputting each in turn so as to avoid loading the entire diff into memory. To retain this pattern, the best approach is to tie the file handle to a class that does the filtering one line at a time. The requisite &quot;tie&quot; class needs only three methods: &quot;TIEHANDLE&quot; &quot;READLINE&quot;, and &quot;CLOSE&quot;. In this example, I've defined them in a different name space than the filter subroutine, so as to simplify SVN::Notify's loading of filters and to keep thing neatly packaged. Note that this filter is applied before SVN::Notify::HTML outputs its diff, so you can modify things before they get marked up by, say, SVN::Notify::HTML::ColorDiff.</p>  <pre>  package My::IO::TrunkStripper;
  sub TIEHANDLE {
      my ($class, $fh) = @_;
      bless { fh =&gt; $fh }, $class;
  }
  sub READLINE {
      my $fh = shift-&gt;{fh};
      defined( my $line = &lt;$fh&gt; ) or return;
      $line =~ s{^((?:-{3}|[+]{3})\s+)trunk/}{$1};
      return $line;
  }
  sub CLOSE {
      close shift-&gt;{fh} or die $! ? &quot;Error closing diff pipe: $!&quot;
                                  : &quot;Exit status $? from diff pipe&quot;;
  }
  package SVN::Notify::Filter::StripTrunkDiff;
  use Symbol ();
  sub diff {
      my ($notifier, $fh) = @_;
      my $filter = Symbol::gensym;
      tie *{ $filter }, 'My::IO::TrunkStripper', $fh;
      return $filter;
  }
    </pre> <p>However, if you don't mind loading the entire diff into memory (because you just <i>know</i> that all of your commits are small [you know that's not true, right?]), you can simplify things by using a data structure and an existing IO module to do the same thing:</p>  <pre>  package SVN::Notify::Filter::StripTrunkDiff;
  use IO::ScalarArray;
  sub diff {
      my ($notifier, $fh) = @_;
      my @lines;
      while (&lt;$fh&gt;) {
          s{^((?:-{3}|[+]{3})\s+)trunk/}{$1};
          push @lines, $_;
      }
      return IO::ScalarArray-&gt;new(\@lines);
  }
    </pre> <p>But do beware of this approach if you're likely to commit changes that would generate very larges diffs!</p> </li> <li>Filter based on parameter <p>You can also add attributes (and therefor command-line options) to SVN::Notify in your filter in order to alter its behavior. This is precisely what the included SVN::Notify::Filter::Trac module does: it adds a new attribute, &quot;trac_url()&quot;, so that it can create the proper Trac links in your commit messages. See the documentation for <b>register_attributes()</b> for details on its arguments mapping attribute names to Getopt::Long rules.</p> <p>Note that this example also makes use of the &quot;content_type()&quot; method of SVN::Notify to determine whether or not to actually do the filtering. This prevents it from inadvertently converting the log file to HTML in plain text messages, such as those sent by default by SVN::Notify, or the plain text part sent by SVN::Notify::Alternative.</p>  <pre>  package SVN::Notify::Filter::Trac;
  SVN::Notify-&gt;register_attributes( trac_url =&gt; 'trac-url=s' );
  sub log_message {
      my ($notify, $lines) = @_;
      return $lines unless $notify-&gt;content_type eq 'text/html';
      my $trac = Text::Trac-&gt;new( trac_url =&gt; $notify-&gt;trac_url );
      return [ $trac-&gt;parse( join $/, @{ $lines } ) ];
  }
    </pre> </li>
</ul> <h2>Contributing Filters</h2>
<p>I created the filtering feature of SVN::Notify in the hopes that all those folks who want new features for SVN::Notify will stop asking me for them and instead start writing them themselves. I should have thought to do it a long time ago, because, in truth, about half the features of SVN::Notify could have been implemented as filters (maybe more than half).</p>
<p>So by all means write your filters for SVN::Notify. If you've think you've got a really good one, or a filter that others will find useful, please <b>do not</b> <b>send it to me.</b> A better option is to package it up and put it on the CPAN. Go ahead! Take an example from this document, if you want, put it in a module, write a few tests, and upload the distribution. Model your distribution on SVN::Notify::Filter::Markdown, which is already separately distributed on CPAN. Let's create a mini-ecosystem of SVN::Notify filters, all available via CPAN. That way, lots of people can take advantage of them, new &quot;features&quot; can be added on a regular basis, and I don't have to keep adding cruft to SVN::Notify itself!</p> <h2>See Also</h2>
<dl> 
<dt>SVN::Notify</dt> 
<dd>The class that makes this stuff all work.</dd> 
<dt>SVN::Notify::HTML</dt> 
<dd>The SVN::Notify class that likely will be most often used when filtering messages. Check its documentation for variations on filter handling from SVN::Notify.</dd> 
<dt>SVN::Notify::Filter::Trac</dt> 
<dd>Filters log messages to convert them from Trac wiki format to HTML. Also demonstrates the ability to add attributes to SVN::Notify (and options to <i>svnnotify</i> for added functionality of the filter.</dd> 
<dt>SVN::Notify::Filter::Markdown</dt> 
<dd>A separate CPAN distribution that filters log messages to convert them from Markdown format to HTML. Check it out to get an idea how to create your own filter distributions on CPAN.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2008-2016 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
