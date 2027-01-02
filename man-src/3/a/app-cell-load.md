---
title: "App::CELL::Load(3)"
name: "app-cell-load"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cell-load/"
description: "App::CELL::Load – find and load message files and config files"
---

<p>App::CELL::Load -- find and load message files and config files</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::CELL::Load;
    # Load App::CELL's internal messages and config params and then
    # attempt to load the application's messages and config params
    $status = App::CELL::Load::init();
    return $status if $status-&gt;not_ok;
    # attempt to determine the site configuration directory
    my $resulthash = App::CELL::Load::get_sitedir();
    # get a reference to a list of configuration files (full paths) of a
    # given type under a given directory
    my $metafiles = App::CELL::Load::find_files( '/etc/CELL', 'meta' );
   
    # load messages from all message file in a given directory and all its
    # subdirectories
    $status = message_files( '/etc/CELL' );
    # load meta, core, and site params from all meta, core, and site
    # configuration files in a given directory and all its subdirectories
    $status = meta_core_site_files( '/etc/CELL' );</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of the App::CELL::Load module is to provide message and config file finding and loading functionality to the App::CELL::Message and App::CELL::Config modules.</p> <h2>PACKAGE VARIABLES</h2>
<p>This module provides the following package variables</p>
<dl> 
<dt>$sharedir - the full path of the sharedir</dt> 
 
<dt>$sharedir_loaded - whether it has been loaded or not</dt> 
 
<dt>@sitedir - the full path of the site configuration directory</dt> 

</dl> <h2>MODULES</h2> <h3>init</h3>
<p>Idempotent initialization function.</p>
<p>Optionally takes a PARAMHASH. The following arguments are recognized:</p>
<dl> 
<dt>&quot;sitedir&quot; -- full path to the/a site dir</dt> 
 
<dt>&quot;enviro&quot; -- name of environment variable containing sitedir path</dt> 
 
<dt>&quot;verbose&quot; -- increase logging verbosity of the load routine</dt> 

</dl>
<p>E.g.:</p>

<pre>    my $status = App::CELL::Load::init( 
                                         sitedir =&gt; '/etc/foo', 
                                         verbose =&gt; 1 
                                      );
</pre>
<p>See App::CELL::Guide for details.</p> <h3>message_files</h3>
<p>Loads message files from the given directory. Takes: full path to configuration directory. Returns: result hash containing 'quantfiles' (total number of files processed) and 'count' (total number of messages loaded).</p> <h3>meta_core_site_files</h3>
<p>Loads meta, core, and site config files from the given directory. Takes: full path to configuration directory. Returns: result hash containing 'quantfiles' (total number of files processed) and 'count' (total number of configuration parameters loaded).</p> <h3>get_sitedir</h3>
<p>This function implements the algorithm described in &quot;Sitedir search algorithm&quot; in App::CELL::Guide to find a sitedir candidate. configuration directory.</p>
<p>On success -- i.e., as soon as the algorithm finds a viable sitedir candidate -- the sitedir (full path) is added to CELL_META_SITEDIR_LIST and an OK status object is returned, with the sitedir in the payload.</p>
<p>On failure, the function returns an ERR or WARN status object containing a description of what went wrong.</p> <h3>find_files</h3>
<p>Takes two arguments: full directory path and config file type.</p>
<p>Always returns an array reference. On &quot;failure&quot;, the array reference will be empty.</p>
<p>How it works: first, the function checks a state variable to see if the &quot;work&quot; of walking the configuration directory has already been done. If so, then the function simply returns the corresponding array reference from its cache (the state hash %resultlist). If this is the first invocation for this directory, the function walks the directory (and all its subdirectories) to find files matching one of the four regular expressions corresponding to the four types of configuration files('meta', 'core', 'site', 'message'). For each matching file, the full path is pushed onto the corresponding array in the cache.</p>
<p>Note that there is a ceiling on the number of files that will be considered while walking the directory tree. This ceiling is defined in the package variable $max_files (see below).</p> <h3>parse_message_file</h3>
<p>This function is where message files are parsed. It takes a PARAMHASH consisting of:</p>
<dl> 
<dt>&quot;File&quot; - filename (full path)</dt> 
 
<dt>&quot;Dest&quot; - hash reference (where to store the message templates).</dt> 

</dl>
<p>Returns: number of stanzas successfully parsed and loaded</p> <h3>parse_config_file</h3>
<p>Parses a configuration file and adds the parameters found to the hashref provided. If a parameter already exists in the hashref, a warning is generated, the existing parameter is not overwritten, and processing continues.</p>
<p>This function doesn't care what type of configuration parameters are in the file, except that they must be scalar values. Since the configuration files are actually Perl modules, the value can even be a reference (to an array, a hash, or a subroutine, or any other complex data structure).</p>
<p>The technique used in the &quot;eval&quot;, derived from Request Tracker, can be described as follows: a local typeglob &quot;set&quot; is defined, containing a reference to an anonymous subroutine. Subsequently, a config file (Perl module) consisting of calls to this &quot;set&quot; subroutine is &quot;require&quot;d.</p>
<p>Note: If even one call to &quot;set&quot; fails to compile, the entire file will be rejected and no configuration parameters from that file will be loaded.</p>
<p>The &quot;parse_config_file&quot; function takes a PARAMHASH consisting of:</p>
<dl> 
<dt>&quot;File&quot; - filename (full path)</dt> 
 
<dt>&quot;Dest&quot; - hash reference (where to store the config params).</dt> 

</dl>
<p>Returns: number of configuration parameters parsed/loaded</p>
<p>(IMPORTANT NOTE: If even one call to &quot;set&quot; fails to compile, the entire file will be rejected and no configuration parameters from that file will be loaded.)</p> <h3>_conf_from_config</h3>
<p>This function takes a target hashref (which points to one of the 'meta', 'core', or 'site' package hashes in &quot;App::CELL::Config&quot;), a config parameter (i.e. a string), config value, config file name, and line number.</p>
<p>Let's imagine that the configuration parameter is &quot;FOO_BAR&quot;. The function first checks if a key named &quot;FOO_BAR&quot; already exists in the package hash (which is passed into the function as %ARGS{'Dest'}). If there isn't one, it creates that key. If there is one, it leaves it untouched and triggers a warning.</p>
<p>Although the arguments are passed to the function in the form of a PARAMHASH, the function converts them into ordinary private variables. This was necessary to avoid extreme notational ugliness.</p>
