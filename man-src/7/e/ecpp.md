---
title: "ecpp(7)"
name: "ecpp"
section: "7"
letter: "e"
url: "/docs/linux/man/7-ecpp/"
description: "ecpp – template language for tntnet(8)"
---

<p>ecpp – template language for tntnet(8)</p>
 <h2>DESCRIPTION</h2>
<p><b>ecpp</b> is the template language used by the tntnet system to generate dynamic content.</p>

<p>A template consists of normal content (normally html data) enriched with special tags, which trigger some special handling.</p>

<p>One ecpp file is compiled into a C++ class. The C++ class is placed into the namespace component. A ecpp file compiled into a C++ class is called component. The name of the class is the basename of the file.</p>
 <h3><b>request</b>, <b>reply</b>, <b>qparam</b></h3>
<p>Each component has 3 parameters: <b>request</b>, <b>reply</b> and <b>qparam</b>. <b>request</b> holds information about the client request like http headers and the url, but also additional parameters specified in the config file tntnet.xml(7). The type of request is <b>tnt::HttpRequest</b>.</p>

<p><b>reply</b> receives the answer from the component. The component can set additional http headers here, set cookies and - most important - generate output. The most important methods here are <b>reply.out()</b> and <b>reply.sout()</b>. Both return a <b>std::ostream</b>, which receives the output of the component. <b>reply.sout()</b> has a filter installed, which translates some characters, with special meanings in html to the corresponding html entities. The characters are <b>&lt;</b>, <b>&gt;</b>, <b></b>, <b>&quot;</b> and <b>'</b>. This is useful for printing values from variables to the html code.</p>

<p><b>qparam</b> holds the query parameters parsed from GET- or POST-parameters or received from other components. The type of <b>qparam</b> is <b>tnt::QueryParams</b>. Normally you use a <b>&lt;%args&gt;</b> block to specify the parameters, but there are special cases, where it is useful to access these directly.</p>
 <h3>component addressing</h3>
<p>Each component has a unique name. The name is composed from the class name, the character '@' and the name of the shared library, it is located. Components can have internal sub components. The name of the internal sub component is appended to the class name separated by a dot (.).</p>
 <h3>special rule for line feeds after a <b>&lt;/%something&gt;</b>-tag</h3>
<p>A line feed immediately after a closing tag for all <b>&lt;%something&gt;</b> blocks are ignored. Hence blocks followed immediately one after another does not generate white space in output, which is often undesirable.</p>
 <h3>errorhandling</h3>
<p>Error handling is done by exception. Tntnet catches all exceptions thrown by components and handles them properly. Exceptions must be derived from std::exception. Exceptions derived from <b>tnt::HttpError</b>, are handled separately. They carry a http return code, which is sent to the client. Other exceptions derived from std::exception, result in a http error code 500 (Internal Server Error).</p>
 <h2>TAGS</h2>
<p><b>&lt;$ expr $&gt;</b> <br/> Print expressions <b>expr</b> to the output stream. The characters <b>&lt;</b>, <b>&gt;</b>, <b></b>, <b>&quot;</b> <br/> and <b>'</b>, which have special meanings in html, are translated to the <br/> corresponding html entities.</p>

<p><b>&lt;$$ expr $&gt;</b> <br/> Print expressions <b>expr</b> without translating characters with special meaning in <br/> html to html entities to the output stream.</p>

<p><b>&lt;? cond ? expr ?&gt;</b> <br/> Conditional output. Print expression <b>expr</b> to the output stream, if <b>cond</b> <br/> evaluates to true. Characters with special meaning in html are translated to <br/> the corresponding html entities.</p>

<p><b>&lt;?? cond ? expr ?&gt;</b> <br/> Conditional output. Print expression <b>expr</b> to the output stream, if <b>cond</b> <br/> evaluates to true. Characters with special meaning in html are not translated <br/> to the corresponding html entities.</p>

<p><b>&lt; component [ arguments ] &gt;</b> <br/> Call the specified component. The output of the component is printed into the <br/> output stream. If the component name does not start with a letter, the <br/> ecpp compiler treats it as a expression, which returns the name of the <br/> component. You must surround the expression in brackets, if it contains <br/> spaces.</p>

<p>The arguments part specify the parameters, the component will receive. <br/> Arguments are name value pairs separated by '='. They are put in the <br/> <b>qparam</b> parameter of the component and are normally declared in the <br/> <b>&lt;%args&gt;</b> block. Values can be specified in 3 forms:</p>

<p>As a plain word without spaces</p>

<p>As a string enclosed in quotation marks</p>

<p>As a expression enclosed in brackets</p>

<p>A single plain word in the argument list is treated as a variable of type <br/> <b>cxxtools::QueryParams</b> and a copy is passed to the component. Other <br/> parameters are added to this copy. If you want to pass all parameters of the <br/> current component put the variable <b>qparam</b> as a plain word in the argument <br/> list.</p>

<p><b>&lt;/component&gt;</b> <br/> Closing tag for a component call. When components are called, this <br/> closing tag might occur later. The code in <b>&lt;%close&gt;</b> block is placed here.</p>

<p><b>&lt;{...}&gt;</b> <br/> C++ inline processing block. The code in this block is copied into the <br/> C++ class unchanged.</p>

<p>A linefeed after the closing tag is not ignored.</p>

<p><b>&lt;#...#&gt;</b> <br/> Comment block. Everything in this block is ignored.</p>

<p><b>&lt;%application [ scope=&quot;component|page|shared|global&quot; ] &gt;...&lt;/%application&gt;</b> <br/> Variables defined here, have the lifetime of the application.</p>

<p>Application scope is automatically locked.</p>

<p><b>&lt;%args&gt;...&lt;/%args&gt;</b> <br/> Defines GET or POST parameters received by the component.</p>

<p>Each argument has a name and optionally a default value. The default value is <br/> delimited by '=' from the name. A single argument definition followed by a <br/> semicolon (;). In the component a variable with the same name of type <br/> std::string is defined, which receives the value.</p>

<p>A argument name can be prefixed by a type definition. The ecpp compiler <br/> generates code, which tries to convert the value with the <b>cxxtools</b> <br/> deserialization operator. If the argument can't be converted, the default <br/> value is set.</p>

<p>Argument names can be postfixed by empty square brackets. This defines a <br/> std::vector with the specified type or std::string, if no type is specified. <br/> This way multiple values with the same name can be received. If a type is <br/> specified, each value is converted to the target type.</p>

<p><b>&lt;%attr&gt;...&lt;/%attr&gt;</b> <br/> Components may define attributes, which can be queried from other components. <br/> These values are strings and are defined by specifying a name followed by '=' <br/> and the string value. No type is allowed here.</p>

<p>A other component can the fetch a reference to the component using <br/> <b>fetchComp(name)</b>. <b>fetchComp</b> is a member of the base class <br/> <b>tnt::EcppComponent</b> of components built with ecpp.</p>

<p>The component has then a member method <b>getAttribute(name)</b>, which returns the <br/> attribute or a empty string when not found. A different default string can be <br/> passed as a second parameter to <b>getAttribute</b>.</p>
 <h3>Example:</h3>
<p>A content component specifies a title:</p>

 
<pre>&lt;%attr&gt;
title = &quot;my title&quot;;
&lt;/%attr&gt;
</pre> 
<p>A component <b>webmain</b> want to add a title depending on a content component:</p>

 
<pre>&lt;head&gt;
  &lt;title&gt;
    &lt;$ fetchComp(&quot;theContent&quot;).getAttribute(&quot;title&quot;, &quot;default title&quot;) $&gt;
  &lt;/title&gt;
  ...
</pre> 
<p>To separate the C++ code from the html, the actual doing can be moved to a C++ <br/> section. The component can then be also called later to generate the content:</p>

 
<pre>&lt;%cpp&gt;
  tnt::Component theContent = fetchComp(&quot;theContent&quot;);
  std::string title = theContent.getAttribute(&quot;title&quot;, &quot;default title&quot;);
&lt;/%cpp&gt;
&lt;head&gt;
  &lt;title&gt;&lt;$ title $&gt;&lt;/title&gt;
  ...
  &lt;div id=&quot;contnent&quot;&gt;
    &lt;{ theContent(request, reply, qparam); }&gt;
  &lt;/div&gt;
</pre> 
<p><b>&lt;%close&gt;...&lt;/%close&gt;</b> <br/> Code in these tags is placed into the calling component, when a closing tag <br/> <b>&lt;/component&gt;</b> is found.</p>

<p>The <b>&lt;%close&gt;</b> receives the same parameters like the corresponding normal <br/> component call.</p>

<p>This tag is deprecated and should not be used any more.</p>

<p><b>&lt;%config&gt;...&lt;/%config&gt;</b> <br/> Often web applications need some configuration like database names or <br/> login information to the database. These configuration variables can be read <br/> from the tntnet.xml. Variable names ended with a semicolon are defined as <br/> static std::string variables and filled from tntnet.xml. A variable can be <br/> prepended by a type. The value from tntnet.xml is then converted with a <br/> <b>std::istream</b>.</p>

<p>You can also specify a default value by appending a '=' and the value to the <br/> variable.</p>
 <h3>Example:</h3> 
<pre>&lt;%config&gt;
  dburl = &quot;sqlite:db=mydbfile.sqlite&quot;;
  int maxvalue = 10;
&lt;/%config&gt;
</pre> 
<p>tntnet.xml: <br/> <b>&lt;dburl&gt;postgresql:dbname=mydb&lt;/dburl&gt;</b></p>

<p><b>&lt;%cpp&gt;...&lt;/%cpp&gt;</b> <br/> C++ processing block. The code between these tags are copied into the <br/> C++ class unchanged.</p>

<p>A linefeed after the closing tag is ignored.</p>

<p><b>&lt;%def name&gt;...&lt;/%def&gt;</b> <br/> Defines a internal sub component with the name name, which can be called like <br/> other components.</p>

<p><b>&lt;%doc&gt;...&lt;/%doc&gt;</b> <br/> Comment block. Everything in this block is ignored.</p>

<p>A linefeed after the closing tag is ignored.</p>

<p><b>&lt;%get&gt;...&lt;/%get&gt;</b> <br/> Works like a <b>&lt;%args&gt;</b> block but receives only GET parameters.</p>

<p><b>&lt;%include&gt;filename&lt;/%include&gt;</b> <br/> The specified file is read and compiled.</p>

<p><b>&lt;%param&gt;...&lt;/%param&gt;</b> <br/> Defines parameter received from calling components. In contrast to <br/> query parameters these variables can be of any type. The syntax (and the <br/> underlying technology) is the same like in scoped variables. See the <br/> description about scoped variables to see how to define parameters. The main <br/> difference is, that a parameter variable has no scope, since the parameter is <br/> always local to the component.</p>

<p><b>&lt;%out&gt; expr &lt;/%out&gt;</b> <br/> Same as <b>&lt;$$ ... $&gt;</b>. Prints the contained C++ expression <b>expr</b>.</p>

<p><b>&lt;%post&gt;...&lt;/%post&gt;</b> <br/> Works like a <b>&lt;%args&gt;</b> block but receives only POST parameters.</p>

<p><b>&lt;%pre&gt;...&lt;/%pre&gt;</b> <br/> Defines C++ code, which is placed outside the C++ class and outside the <br/> namespace definition. This is a good place to define #include directives.</p>

<p><b>&lt;%request [ scope=&quot;component|page|shared|global&quot; ] &gt;...&lt;/%request&gt;</b> <br/> Define request scope variables. Variables defined here, has the lifetime of <br/> the request.</p>

<p><b>&lt;%session [ scope=&quot;component|page|shared|global&quot; ] &gt;...&lt;/%session&gt;</b> <br/> Variables defined here, has the lifetime of the session.</p>

<p>Sessions are identified with cookies. If a <b>&lt;%session&gt;</b> block is defined <br/> somewhere in a component, a session cookie is sent to the client.</p>

<p>Sessions are automatically locked.</p>

<p><b>&lt;%securesession [ scope=&quot;component|page|shared|global&quot; ] &gt;...&lt;/%securesession&gt;</b> <br/> Secure session is just like session but a secure cookie is used to identify <br/> the session. Secure cookies are transferred only over a ssl connection from <br/> the browser and hence the variables are only kept in a ssl secured <br/> application.</p>

<p>If a variable defined here is used in a non ssl page, the variable values are <br/> lost after the current request.</p>

<p><b>&lt;%sout&gt; expr &lt;/%sout&gt;</b> <br/> Same as <b>&lt;$ ... $&gt;</b>. Prints the contained C++ expression <b>expr</b>. The characters <br/> <b>&lt;</b>, <b>&gt;</b>, <b></b>, <b>&quot;</b> and <b>'</b>, which have special meanings in html, are translated to the <br/> corresponding html entities.</p>

<p><b>&lt;%thread [ scope=&quot;component|page|shared|global&quot; ] &gt;...&lt;/%thread&gt;</b> <br/> Variables defined here, has the lifetime of the thread. Each thread has his <br/> own instance of these variables.</p>

<p>Thread scope variables do not need to be locked at all, because they are only <br/> valid in the current thread.</p>
 <h2>SCOPED VARIABLES</h2>
<p>Scoped variables are c++ variables, whose lifetime is handled by tntnet. These variables has a lifetime and a scope. The lifetime is defined by the tag, used to declare the variable and the scope is passed as a parameter to the tag.</p>

<p>There are 5 different lifetimes for scoped variables:</p>

<p><b>request</b> <br/> The variable is valid in the current request. The tag is <b>&lt;%request&gt;</b>.</p>

<p><b>application</b> <br/> The variable is valid in the application. The tag is <b>&lt;%application&gt;</b>. The <br/> application is specified by the shared library of the top level component.</p>

<p><b>session</b> <br/> The variable is valid for the current session. The tag is <b>&lt;%session&gt;</b>. If at <br/> least session variable is declared in the current request, a session cookie is <br/> sent to the client.</p>

<p><b>thread</b> <br/> The variable is valid in the current thread. The tag is <b>&lt;%thread&gt;</b>.</p>

<p><b>param</b> <br/> The variable receives parameters. The tag is <b>&lt;%param&gt;</b>.</p>

<p>And 3 scopes:</p>

<p><b>component</b> <br/> The variable is only valid in the same component. This is the default scope.</p>

<p><b>page</b> <br/> The variable is shared between the components in a single ecpp file. You can <br/> specify multiple internal sub components in a <b>&lt;%def&gt;</b> block. Variables, <br/> defined in page scope are shared between these sub components.</p>

<p><b>global</b> or <b>shared</b> <br/> Variables are shared between all components. If you define the same variable <br/> with shared scope in different components, they must have the same type. This <br/> is achieved most easily defining them in a separate file and include them <br/> with a <b>&lt;%include&gt;</b> block. The <b>global</b> and <b>shared</b> are just synonyms.</p>

<p>Variables are automatically locked as needed. If you use session variables, <br/> tntnet ensures, that all requests of the same session are serialized. If you <br/> use application variables, tntnet serializes all requests to the same <br/> application scope. Request and thread scope variables do not need to be <br/> locked at all, because they are not shared between threads.</p>
 <h3>Syntax of scoped variables</h3>
<p>Scoped variables are declared with exactly the same syntax as normal variables in c++ code. They can be of any type and are instantiated, when needed. Objects, which do not have default constructors, need to be specified with proper constructor parameters in brackets or separated by '='. The parameters are only used, if the variable need to be instantiated. This means, that parameters to e.g. application scope variables are only used once. When the same component is called later in the same or another request, the parameters are not used any more.</p>
 <h3>Examples</h3>
<p>Specify a application specific shared variable, which is initialized with 0:</p>

 
<pre>&lt;%application&gt;
unsigned count = 0;
&lt;/%application&gt;
</pre> 
<p>Specify a variable with a user defined type, which holds the state of the session:</p>

 
<pre>&lt;%session&gt;
MyClass sessionState;
&lt;/%session&gt;
</pre> 
<p>Specify a persistent database connection, which is initialized, when first needed and hold for the lifetime of the current thread. This variable may be used in other components:</p>

 
<pre>&lt;%thread scope=&quot;shared&quot;&gt;
tntdb::Connection conn(dburl);
&lt;/%thread&gt;
</pre>  <h2>AUTHOR</h2>
<p>This manual page was written by Tommi Mäkitalo ⟨tommi@tntnet.org⟩.</p>
 <h2>SEE ALSO</h2>
<p>tntnet(8), ecppc(1)</p>
