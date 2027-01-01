---
title: "XMLTV::Grab_XML(3)"
name: "xmltv-grab_xml"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-grab_xml/"
description: "XMLTV::Grab_XML – Perl extension to fetch raw XMLTV data from a site"
---

<p>XMLTV::Grab_XML – Perl extension to fetch raw XMLTV data from a site</p> <h2>SYNOPSIS</h2>
<pre><code>    package Grab_XML_rur;
    use base 'XMLTV::Grab_XML';
    sub urls_by_date( $ ) { my $pkg = shift; ... }
    sub country( $ ) { my $pkg = shift; return 'Ruritania' }
    # Maybe override a couple of other methods as described below...
    Grab_XML_rur-&gt;go();</code></pre><h2>DESCRIPTION</h2>
<p>This module helps to write grabbers which fetch pages in XMLTV format from some website and output the data. It is not used for grabbers which scrape human-readable sites.</p>
<p>It consists of several class methods (package methods). The way to use it is to subclass it and override some of these.</p> <h2>METHODS</h2>
<dl> 
<dt>XMLTV::Grab_XML-&gt;<b>date_init()</b></dt> 
<dd>Called at the start of the program to set up Date::Manip. You might want to override this with a method that sets the timezone.</dd> 
<dt>XMLTV::Grab_XML-&gt;<b>urls_by_date()</b></dt> 
<dd>Returns a hash mapping YYYYMMDD dates to a URL where listings for that date can be downloaded. This method is abstract, you must override it. <p>Arguments: the command line options for --config-file and --quiet.</p> </dd> 
<dt>XMLTV::Grab_XML-&gt;xml_from_data(data)</dt> 
<dd>Given page data for a particular day, turn it into XML. The default implementation just returns the data unchanged, but you might override it if you need to decompress the data or patch it up.</dd> 
<dt>XMLTV::Grab_XML-&gt;<b>configure()</b></dt> 
<dd>Configure the grabber if needed. Arguments are --config-file option (or undef) and --quiet flag (or undef). <p>This method is not provided in the base class; if you don't provide it then attempts to --configure will give a message that configuration is not necessary.</p> </dd> 
<dt>XMLTV::Grab_XML-&gt;nextday(day)</dt> 
<dd>Bump a YYYYMMDD date by one. You probably shouldn't override this.</dd> 
<dt>XMLTV::Grab_XML-&gt;<b>country()</b></dt> 
<dd>Return the name of the country you're grabbing for, used in usage messages. Abstract.</dd> 
<dt>XMLTV::Grab_XML-&gt;<b>usage_msg()</b></dt> 
<dd>Return a command-line usage message. This calls country(), so you probably need to override only that method.</dd> 
<dt>XMLTV::Grab_XML-&gt;<b>get()</b></dt> 
<dd>Given a URL, fetch the content at that URL. The default implementation calls <b>XMLTV::Get_nice::get_nice()</b> but you might want to override it if you need to do wacky things with http requests, like cookies. <p>Note that while this method fetches a page, xml_from_data() does any further processing of the result to turn it into XML.</p> </dd> 
<dt>XMLTV::Grab_XML-&gt;<b>go()</b></dt> 
<dd>The main program. Parse command line options, fetch and write data. <p>Most of the options are fairly self-explanatory but this routine also calls the XMLTV::Memoize module to look for a <b>--cache</b> argument. The functions memoized are those given by the cachables() method.</p> </dd> 
<dt>XMLTV::Grab_XML-&gt;<b>cachables()</b></dt> 
<dd>Returns a list of names of functions which could reasonably be memoized between runs. This will normally be whatever function fetches the web pages - you memoize that to save on repeated downloads. A subclass might want to add things to this list if it has its own way of fetching web pages.</dd> 
<dt>XMLTV::Grab_XML-&gt;<b>remove_early_stop_times()</b></dt> 
<dd>Checks each stop time and removes it if it's before the start time. <p>Argument: the XML to correct Returns: the corrected XML</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ed Avis, ed@membled.com</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/3-xmltv/">XMLTV</a></b>(3).</p>
