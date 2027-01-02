---
title: "sur(1)"
name: "sur"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sur/"
description: "sur – subtle user repository"
---

<p><b>sur</b> - subtle user repository</p> <h2>SYNOPSIS</h2>
<pre><code>sur COMMAND OPTIONS</code></pre><h2>DESCIPTION</h2>
<p><b>sur</b> is the <i>subtle user repository</i> and a manager for sublets in a rubygems like fashion.</p>
<p>The main goal of <b>sur</b> is to help the user managing sublets and to have a central point where new sublets can be found. Addionally <b>sur</b> has some capabilities to create and test sublets.</p> <h2>COMMANDS</h2>
<ul> <li><b>sur</b> <i>annotate</i> NAME [-v VERSION|-h] <br/> Mark a sublet as to be reviewed</li> <li><b>sur</b> <i>build</i> SPEC <br/> Create a sublet package</li> <li><b>sur</b> <i>config</i> NAME <br/> Show available config settings of a sublet</li> <li><b>sur</b> <i>fetch</i> NAME <br/> Download sublet to current directory</li> <li><b>sur</b> <i>help</i> <br/> Show this help and exit</li> <li><b>sur</b> <i>grabs</i> NAME <br/> Show available grabs provided by a sublet</li> <li><b>sur</b> <i>info</i> NAME <br/> Show info about an installed sublet</li> <li><b>sur</b> <i>install</i> NAME [-R|-t|-v VERSION|-h] <br/> Install a sublet</li> <li><b>sur</b> <i>list</i> [-l|-r|-h] <br/> List local/remote sublets</li> <li><b>sur</b> <i>notes</i> NAME <br/> Show notes about a sublet</li> <li><b>sur</b> <i>query</i> NAME [-e|-l|-r|-t|-v VERSION|-h] <br/> Query for a sublet (e.g clock, clock -v 0.3)</li> <li><b>sur</b> <i>reorder</i> <br/> Reorder installed sublets for loading order</li> <li><b>sur</b> <i>server</i> [-p PORT|-h] <br/> Serve sublets (default: http://localhost:4567)</li> <li><b>sur</b> <i>submit</i> FILE <br/> Submit a sublet to SUR</li> <li><b>sur</b> <i>template</i> FILE <br/> Create a new sublet template in current dir</li> <li><b>sur</b> <i>test</i> NAME [-C VALUE|-h] <br/> Test given sublets for syntax and functionality</li> <li><b>sur</b> <i>uninstall</i> NAME [-R|-t|-v VERSION|-h] <br/> Uninstall a sublet</li> <li><b>sur</b> <i>unpack</i> NAME [-t|-v VERSION|-h] <br/> Unpack a sublet in current directory</li> <li><b>sur</b> <i>update</i> [-l|-r|-h] <br/> Update local/remote sublet cache</li> <li><b>sur</b> <i>upgrade</i> [-R|-y|-h] <br/> Upgrade all installed sublets</li> <li><b>sur</b> <i>version</i> <br/> Show version info and exit</li> <li><b>sur</b> <i>yank</i> NAME <br/> Delete sublet from server</li>
</ul>
<dl> 
 

</dl> <h2>OPTIONS</h2>
<ul> <li><b>annotate</b> NAME [-v VERSION|-h] <br/> <b>-v</b>, <b>--version</b> VERSION Annotate a specific version <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>fetch</b> NAME [-t|-v VERSION|-h] <br/> <b>-t</b>, <b>--tags</b> Include tags in search <br/> <b>-v</b>, <b>--version</b> VERSION Annotate a specific version <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>install</b> NAME [-R|-t|-v VERSION|-h] <br/> <b>-R</b>, <b>--reload</b> Reload sublets after installing <br/> <b>-t</b>, <b>--tags</b> Include tags in search <br/> <b>-v</b>, <b>--version</b> VERSION Search for a specific version <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>list</b> [-l|-r|-h] <br/> <b>-l</b>, <b>--local</b> Select local repository (default) <br/> <b>-r</b>, <b>--remote</b> Select remote repository <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>query</b> NAME [-e|-l|-r|-t|-v VERSION|-h] <br/> <b>-e</b>, <b>--regex</b> Use regex for query <br/> <b>-l</b>, <b>--local</b> Select local repository (default) <br/> <b>-r</b>, <b>--remote</b> Select remote repository <br/> <b>-t</b>, <b>--tags</b> Include tags in search <br/> <b>-v</b>, <b>--version</b> VERSION Search for a specific version <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>server</b> [-p PORT|-h] <br/> <b>-p</b>, <b>--port</b> Select a specific port <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>test</b> NAME [-C VALUE|-h] <br/> <b>-C</b>, <b>--config VALUE</b> Add config value (can be used multiple times) <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>unpack</b> NAME [-t|-v VERSION|-h] <br/> <b>-t</b>, <b>--tag</b> Search for a specific tag <br/> <b>-v</b>, <b>--version</b> VERSION Search for a specific version <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>uninstall</b> NAME [-R|-t|-v VERSION|-h] <br/> <b>-R</b>, <b>--reload</b> Reload sublets after installing <br/> <b>-t</b>, <b>--tag</b> Search for a specific tag <br/> <b>-v</b>, <b>--version</b> VERSION Search for a specific version <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>update</b> [-l|-r|-h] <br/> <b>-l</b>, <b>--local</b> Select local repository (default) <br/> <b>-r</b>, <b>--remote</b> Select remote repository <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li> <li><b>upgrade</b> [-R|-y|-h] <br/> <b>-R</b>, <b>--reload</b> Reload sublets after upgrading <br/> <b>-y</b>, <b>--yes</b> Assume yes to questions <br/> <b>-h</b>, <b>--help</b> Show this help and exit</li>
</ul>
<dl> 
 

</dl> <h2>EXAMPLES</h2>
<pre>sur install clock
sur query -r clock
sur uninstall -v 0.1 clock</pre> <h2>SPECIFICATION</h2>
<p>In order to create a sublet, you need to create a specifiction which basically contains some information about your sublet.</p>
<p>Here is a list of known attributes:</p>
<dl> 
<dt>•</dt> 
<dd><b>name</b> <br/> Name of the sublet</dd>
<dd><b>Example:</b> spec.name = &quot;Sublet&quot;</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>version</b> <br/> Version of the sublet</dd>
<dd><b>Example:</b> spec.version = &quot;0.1&quot;</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>tags</b> <br/> List of tags to categorize the sublet</dd>
<dd><b>Example:</b> spec.tags = [ &quot;Broken&quot; ]</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>files</b> <br/> List of files in the sublet</dd>
<dd><b>Example:</b> spec.files = [ &quot;sublet.rb&quot; ]</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>icons</b> <br/> List of supplied icons</dd>
<dd><b>Example:</b> spec.icons = [ &quot;icon.xbm&quot; ]</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>description</b> <br/> Description of the sublet</dd>
<dd><b>Example:</b> spec.description = &quot;A shiny new sublet&quot;</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>notes</b> <br/> Longer description of the sublet</dd>
<dd><b>Example:</b> spec.notes = &lt;&lt;NOTES <br/> &quot;This sublet is just a dummy, have fun with it!&quot; <br/> NOTES</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>authors</b> <br/> List of authors of the sublet in case there are more than one</dd>
<dd><b>Example:</b> spec.authors = [ &quot;You&quot; ]</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>contact</b> <br/> Contact mail address</dd>
<dd><b>Example:</b> spec.contact = &quot;your@mail.com&quot;</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>date</b> <br/> Date of creation</dd>
<dd><b>Example:</b> spec.date = &quot;Sat Sep 13 19:00 CET 2008&quot;</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>config</b> <br/> Description of config settings</dd>
<dd><b>Example:</b> spec.config = [ <br/> {</dd> 
 
<dd> <pre>:name        =&gt; &quot;format_string&quot;,
:type        =&gt; &quot;string&quot;,
:description =&gt; &quot;Format of the clock (man date)&quot; },
:def_value   =&gt; &quot;Default value&quot;</pre> </dd> 
 
 
 
<dd>} <br/> ]</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>grabs</b> <br/> Description of grabs</dd>
<dd><b>Example:</b> spec.grabs = [ <br/> {</dd> 
 
<dd> <pre>:SubletTest =&gt; &quot;Test grab&quot;,</pre> </dd> 
 
 
 
<dd>} <br/> ]</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>required_version</b> <br/> Required version of subtle</dd>
<dd><b>Example:</b> spec.required_version = &quot;0.9.10&quot;</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b>add_dependency(name, version)</b> <br/> Add a gem dependency</dd>
<dd><b>Example</b>: spec.add_dependency(&quot;a_gem&quot;, &quot;0.0&quot;)</dd></dl>
<p>If you use the <b>template</b> command <b>sur</b> will create an empty template with a spec file.</p> <h2>BUGS</h2>
<p>Report bugs at http://subforge.org/projects/subtle/issues <br/> Homepage: http://subtle.subforge.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Christoph Kappel <i>unexist@dorfelite.net</i></p> <h2>SEE ALSO</h2>
<p>surserver(1), subtle(1), subtler(1), subtlext(1)</p>
