---
title: "roodi(1)"
name: "roodi"
section: "1"
letter: "r"
url: "/docs/linux/man/1-roodi/"
description: "roodi – Roodi stands for Ruby Object Oriented Design Inferometer."
---

<p>roodi – Roodi stands for Ruby Object Oriented Design Inferometer.</p>
 <h2>SYNOPSIS</h2>
<pre><code>roodi [options] [pattern ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Roodi</b> stands for Ruby Object Oriented Design Inferometer. It parses your Ruby code and warns you about design issues you have based on the checks that is has configured.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-config=</b><i>config-file</i></dt> 
<dd>Provide your own <i>config-file</i>. The <i>config-file</i> is a YAML file that lists the checks to be included. Each check can optionally include a hash of options that are passed to the check to configure it. For example, the default config file looks like this: <p> <br/> AssignmentInConditionalCheck: { } <br/> CaseMissingElseCheck: { } <br/> ClassLineCountCheck: { line_count: 300 } <br/> ClassNameCheck: { pattern: !ruby/regexp /^[A-Z][a-zA-Z0-9]*$/ } <br/> CyclomaticComplexityBlockCheck: { complexity: 4 } <br/> CyclomaticComplexityMethodCheck: { complexity: 8 } <br/> EmptyRescueBodyCheck: { } <br/> ForLoopCheck: { } <br/> MethodLineCountCheck: { line_count: 20 } <br/> MethodNameCheck: { pattern: !ruby/regexp /^[_a-z&lt;&gt;=\[\]|+-\*`]+[_a-z0-9_&lt;&gt;=~@\[\]]*[=!\?]?$/ } <br/> ModuleLineCountCheck: { line_count: 300 } <br/> ModuleNameCheck: { pattern: !ruby/regexp /^[A-Z][a-zA-Z0-9]*$/ } <br/> ParameterNumberCheck: { parameter_count: 5 }</p>  </dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>Check all ruby files in a rails app: <br/> roodi &quot;rails_app/**/*.rb&quot;</p>
<p>Check one controller and one model file in a rails app: <br/> roodi app/controller/sample_controller.rb app/models/sample.rb</p>
<p>Check one controller and all model files in a rails app: <br/> roodi app/controller/sample_controller.rb &quot;app/models/*.rb&quot;</p>
<p>Check all ruby files in a rails app with a custom configuration file: <br/> roodi -config=my_roodi_config.yml &quot;rails_app/**/*.rb&quot;</p>
<p>If you're writing a check, it is useful to see the structure of a file the way that Roodi tokenizes it (via ruby_parser). Use: <br/> <b>roodi-describe</b> [filename]</p>
 <h2>SEE ALSO</h2>
<p><b>roodi-describe</b>(1) <br/> <i>http://roodi.rubyforge.org</i></p>
 <h2>FILES</h2>
<dl> 
<dt>/etc/roodi.yml</dt> 
<dd>Roodi default <i>config-file</i>.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Marty Andrews &lt;marty@cogent.co&gt;</p>
 <h2>VERSION</h2>
<p><b>Roodi</b>, version 2.2.0</p>
