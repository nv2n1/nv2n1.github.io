---
title: "UR::DataSource::FileMux(3)"
name: "ur-datasource-filemux"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-datasource-filemux/"
description: "UR::DataSource::FileMux – Parent class for datasources which can multiplex many files together"
---

<p>UR::DataSource::FileMux – Parent class for datasources which can multiplex many files together</p> <h2>DEPRECATED</h2>
<p>This module is deprecated. Use UR::DataSource::Filesystem instead.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyNamespace::DataSource::MyFileMux;
  class MyNamespace::DataSource::MyFileMux {
      is =&gt; ['UR::DataSource::FileMux', 'UR::Singleton'],
  };
  sub column_order { ['thing_id', 'thing_name', 'thing_color'] }
  sub sort_order { ['thing_id'] }
  sub delimiter { "\t" }
  sub constant_values { ['thing_type'] }
  sub required_for_get { ['thing_type'] }
  sub file_resolver {
      my $thing_type = shift;
      return '/base/path/to/files/' . $thing_type;
  }
  package main;
  class MyNamespace::ThingMux {
      id_by =&gt; ['thing_id', 'thing_type' ],
      has =&gt; ['thing_id', 'thing_type', 'thing_name','thing_color'],
      data_source =&gt; 'MyNamespace::DataSource::MyFileMux',
  };
  my @objs = MyNamespace::Thing-&gt;get(thing_type =&gt; 'people', thing_name =&gt; 'Bob');</code></pre><h2>DESCRIPTION</h2>
<p>UR::DataSource::FileMux provides a framework for file-based data sources where the data files are split up between one or more parameters of the class. For example, in the synopsis above, the data for the class is stored in several files in the directory /base/path/to/files/. Each file may have a name such as 'people' and 'cars'.</p>
<p>When a <b>get()</b> request is made on the class, the parameter 'thing_type' must be present in the rule, and the value of that parameter is used to complete the file's pathname, via the <b>file_resolver()</b> function. Note that even though the 'thing_type' parameter is not actually stored in the file, its value for the loaded objects gets filled in because that parameter exists in the <b>constant_values()</b> configuration list, and in the <b>get()</b> request.</p> <h3>Configuration</h3>
<p>These methods determine the configuration for your data source and should appear as properties of the data source or as functions in the package.</p>
<dl> 
<dt><b>delimiter()</b></dt> 
 
<dt><b>record_separator()</b></dt> 
 
<dt><b>skip_first_line()</b></dt> 
 
<dt><b>column_order()</b></dt> 
 
<dt><b>sort_order()</b></dt> 
<dd>These configuration items behave the same as in a UR::DataSource::File-based data source.</dd> 
<dt><b>required_for_get()</b></dt> 
<dd><b>required_for_get()</b> should return a listref of parameter names. Whenever a <b>get()</b> request is made on the class, the listed parameters must appear in the rule, or be derivable via <b>UR::Context::infer_property_value_from_rule()</b>.</dd> 
<dt><b>file_resolver()</b></dt> 
<dd><b>file_resolver()</b> is called as a function (not a method). It should accept the same number of parameters as are mentioned in <b>required_for_get()</b>. When a <b>get()</b> request is made, those named parameters are extracted from the rule and passed in to the <b>file_resolver()</b> function in the same order. <b>file_resolver()</b> must return a string that is used as the pathname to the file that contains the needed data. The function must not have any other side effects. <p>In the case where the data source is a regular object (not a UR::Singleton'), then the file_resover parameter should return a coderef.</p> </dd> 
<dt><b>constant_values()</b></dt> 
<dd><b>constant_values()</b> should return a listref of parameter names. These parameter names are used by the object loader system to fill in data that may not be present in the data files. If the class has parameters that are not actually stored in the data files, then the parameter values are extracted from the rule and stored in the loaded object instances before being returned to the user. <p>In the synopsis above, thing_type is not stored in the data files, even though it exists as a parameter of the MyNamespace::ThingMux class.</p> </dd>
</dl> <h3>Theory of Operation</h3>
<p>As part of the data-loading infrastructure inside UR, the parameters in a <b>get()</b> request are transformed into a UR::BoolExpr instance, also called a rule. UR::DataSource::FilMux hooks into that infrastructure by implementing <b>create_iterator_closure_for_rule()</b>. It first collects the values for all the parameters mentioned in <b>required_for_get()</b> by passing the rule and needed parameter to <b>infer_property_value_from_rule()</b> of the current Context. If any of the needed parameters is not resolvable, an exception is raised.</p>
<p>Some of the rule's parameters may have multiple values. In those cases, all the combinations of values are expanded. For example of param_a has 2 values, and param_b has 3 values, then there are 6 possible combinations.</p>
<p>For each combination of values, the <b>file_resolver()</b> function is called and returns a pathname. For each pathname, a file-specific data source is created (if it does not already exist), the <b>server()</b> configuration parameter created to return that pathname. Other parameters are copied from the values in the FileMux data source, such as column_names and delimiter. <b>create_iterator_closure_for_rule()</b> is called on each of those data sources.</p>
<p>Finally, an iterator is created to wrap all of those iterators, and is returned.</p> <h2>INHERITANCE</h2>
<p>UR::DataSource</p> <h2>SEE ALSO</h2>
<p>UR, UR::DataSource, UR::DataSource::File</p>
