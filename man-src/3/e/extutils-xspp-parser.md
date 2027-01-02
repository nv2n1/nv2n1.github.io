---
title: "ExtUtils::XSpp::Parser(3)"
name: "extutils-xspp-parser"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-parser/"
description: "ExtUtils::XSpp::Parser – an XS++ parser"
---

<p>ExtUtils::XSpp::Parser – an XS++ parser</p> <h3>ExtUtils::XSpp::Parser::new( file =&gt; path )</h3>
<p>Create a new XS++ parser.</p> <h3>ExtUtils::XSpp::Parser::parse</h3>
<p>Parse the file data; returns true on success, false otherwise, on failure &quot;get_errors&quot; will return the list of errors.</p> <h3>ExtUtils::XSpp::Parser::get_data</h3>
<p>Returns a list containing the parsed data. Each item of the list is a subclass of &quot;ExtUtils::XSpp::Node&quot;</p> <h3>ExtUtils::XSpp::Parser::get_errors</h3>
<p>Returns the parsing errors as an array.</p> <h3>ExtUtils::XSpp::Parser::load_plugin</h3>
<p>Loads the specified plugin and calls its &quot;register_plugin&quot; method.</p> <h3>ExtUtils::XSpp::Parser::add_post_process_plugin</h3>
<p>Adds the specified plugin to be called after parsing is complete to modify the parse tree before it is emitted.</p> <h3>ExtUtils::XSpp::Parser::add_class_tag_plugin</h3>
<p>Adds the specified plugin to the list of plugins that can handle custom %foo annotations for a class.</p> <h3>ExtUtils::XSpp::Parser::add_function_tag_plugin</h3>
<p>Adds the specified plugin to the list of plugins that can handle custom %foo annotations for a function.</p> <h3>ExtUtils::XSpp::Parser::add_method_tag_plugin</h3>
<p>Adds the specified plugin to the list of plugins that can handle custom %foo annotations for a function.</p> <h3>ExtUtils::XSpp::Parser::add_argument_tag_plugin</h3>
<p>Adds the specified plugin to the list of plugins that can handle custom %foo annotations for an arguments.</p> <h3>ExtUtils::XSpp::Parser::add_toplevel_tag_plugin</h3>
<p>Adds the specified plugin to the list of plugins that can handle custom %foo top level directives.</p>
