---
title: "Publican(3)"
name: "publican"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican/"
description: "Publican – Used to control settings for sub modules."
---

<p>Publican – Used to control settings for sub modules.</p> <h2>VERSION</h2>
<p>This document describes Publican version $VERSION</p> <h2>SYNOPSIS</h2>
<pre><code>    use Publican;
    my $publican = Publican-&gt;new({DEBUG =&gt; 1});</code></pre><h2>DESCRIPTION</h2>
<p>Handles general configuration of all sub modules.</p> <h2>INTERFACE</h2> <h3>_load_config</h3>
<p>Private method for loading a config file</p> <h3>_validate_config</h3>
<p>Private method for validating configuration</p> <h3>new</h3>
<p>Create a Publican object.</p>
<p>my $publican = Publican-&gt;new({debug =&gt; 1});</p>
<p><i>Parameters:</i></p>

<pre>   configfile       Override Configuration file to use.
   debug            Use debug mode for messages.
   common_config    Override path to coomo configuration files.
   common_content   Override path to common content files.
</pre> <h3>debug_msg</h3>
<p>Print out debugging information.</p> <h3>param</h3>
<p>Return the current value of a configuration parameter</p>
<p>$publican-&gt;param('debug');</p> <h3>help_config</h3>
<p>Display a list of config file parameters and a short description of them.</p> <h3>dir_list</h3>
<p>list all the files in a directory, and its sub-directories, matching the supplied regex.</p> <h3>get_all_langs</h3>
<p>Get all valid language directories.</p> <h3>logger</h3>
<p>Log something, currently emits to STDOUT</p>
<p>TODO: consider using Log::Dispatch or similar</p> <h3>valid_lang</h3>
<p>Is the requested language valid according to I18N::LangTags::List</p> <h3>maketext</h3>
<p>Get localised strings</p> <h3>run_xslt</h3>
<p>Apply the supplied xslt file to the supplied XML and return a string of the output.</p> <h3>new_tree</h3>
<p>Create a new XML::TreeBuilder object with the required attributes for DocBook.</p>
<p>TODO: Make XmlClean use this.</p> <h3>dtd_string</h3>
<p>Returns a valid DTD for the DocBook tag supplied.</p>
<p>Parameters: 	tag	 The root tag for this file 	dtdver	 The DTD version 	ent_file An entity file to include (optional)</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h3>print_banned_tags</h3>
<p>Print a list of tags that are not supported.</p> <h3>add_revision</h3>
<p>Add a full entry in to the revision history.</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h3>get_ed_rev</h3>
<p>Get the current edition (version) and release from the Revision History file.</p>
<p>Parameters: language, bump.</p>
<p>If bump is set the returned revision will increment before it's returned.</p>
<p>## BUGBUG this should be moved to the DocBook sub classes</p> <h3>fcopy</h3>
<p>UTF8 escape calls to File::Copy::Recursive</p> <h3>fmove</h3>
<p>UTF8 escape calls to File::Copy::Recursive</p> <h3>rcopy</h3>
<p>UTF8 escape calls to File::Copy::Recursive</p> <h3>rcopy_glob</h3>
<p>UTF8 escape calls to File::Copy::Recursive</p> <h3>dircopy</h3>
<p>UTF8 escape calls to File::Copy::Recursive</p> <h3>dirmove</h3>
<p>UTF8 escape calls to File::Copy::Recursive</p> <h3>params_as_docbook</h3>
<p>Returns DocBook chunks describing all the configuration options. Used to generate autodocs.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;unknown args %s&quot;</dt> 
<dd>All subs with named parameters will return this error when unexpected named arguments are provided.</dd> 
<dt>&quot;%s is a required argument&quot;</dt> 
<dd>Any sub with a mandatory parameter will return this error if the parameter is undef.</dd> 
<dt>&quot;Config file not found: %s&quot;</dt> 
<dd>publican can not find the named configuration file.</dd> 
<dt>&quot;Failed to load config file: %s&quot;</dt> 
<dd>The named configuration file could not be loaded.</dd> 
<dt>&quot;Can't locate required file: %s&quot;</dt> 
<dd>A file required for processing could not be found.</dd> 
<dt>&quot;title not found in Info file&quot;</dt> 
<dd>The &lt;type&gt;_Info.xml file does not contain a title tag.</dd> 
<dt>&quot;productname not found in Info file&quot;</dt> 
<dd>The &lt;type&gt;_Info.xml file does not contain a productname tag.</dd> 
<dt>&quot;productnumber not found in Info file&quot;</dt> 
<dd>The &lt;type&gt;_Info.xml file does not contain a productnumber tag.</dd> 
<dt>&quot;pubsnumber not found in Info file&quot;</dt> 
<dd>The &lt;type&gt;_Info.xml file does not contain a pubsnumber tag.</dd> 
<dt>&quot;Failed to load brand default config file&quot;</dt> 
<dd>A detected defaults.cfg for the current brand could not be loaded.</dd> 
<dt>&quot;Failed to load brand overrides config file&quot;</dt> 
<dd>A detected overrides.cfg for the current brand could not be loaded.</dd> 
<dt>&quot;Could not create a Publican::Localise object&quot;</dt> 
<dd>Could not create a Publican::Localise object</dd> 
<dt>&quot;Can't open directory&quot;</dt> 

</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Publican requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Carp version Config::Simple XML::TreeBuilder I18N::LangTags::List Term::ANSIColor File::Find::Rule; Publican::Localise;</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
