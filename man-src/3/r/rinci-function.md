---
title: "Rinci::function(3)"
name: "rinci-function"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rinci-function/"
description: "Rinci::function – Metadata for your functions/methods"
---

<p>Rinci::function – Metadata for your functions/methods</p> <h2>SPECIFICATION VERSION</h2>
<pre> 1.1
</pre> <h2>VERSION</h2>
<p>This document describes version 1.1.104 of Rinci::function (from Perl distribution Rinci), released on 2023-09-30.</p> <h2>INTRODUCTION</h2>
<p>This document describes metadata for functions/methods. Since the metadata properties describe features and the way a function works, this document also describes how a function should support those properties.</p>
<p>This specification is part of Rinci. Please do a read up on it first, if you have not already done so.</p> <h2>SPECIFICATION</h2> <h3>Enveloped result</h3>
<p>Function should return an enveloped result to express error code/message as well as actual result. The envelope can be produced by the function itself, or added by a wrapper tool. Result envelope is modeled after HTTP or PSGI response; it is an array in the following format:</p>

<pre> [STATUS*, MESSAGE, RESULT, META]
</pre>
<p>STATUS is a 3-digit integer and is the only required element, much like HTTP response status code and is explained further in &quot;Envelope status codes&quot;. MESSAGE is a string containing error message. RESULT (or PAYLOAD) is the actual content to be returned and can be omitted or set to undef if the function does not need to return anything. META is called result metadata, a defhash containing extra data, analogous to HTTP response headers. Result metadata is specified further in Rinci::resmeta.</p>
<p>Some example of an enveloped results:</p>

<pre> [200]
 [200, &quot;OK&quot;, 42]
 [404, &quot;Not found&quot;]
 [200, &quot;Account created&quot;, {id=&gt;9323}, {}]
 [500, &quot;Can't delete foo: permission denied&quot;, undef,
  {&quot;cmdline.exit_code&quot;=&gt;300, perm_err=&gt;1}]
</pre>
<p>As mentioned, an enveloped result can contain error code/message as well as the actual result. It can also be easily converted to HTTP response message. And it can also contain extra data, useful for things like the transaction protocol (explained in Rinci::Transaction).</p> <h3>Special arguments</h3>
<p>Special arguments are some known arguments that start with dash (&quot;-&quot;) and serve special purposes. You need not specify them in the &quot;args&quot; metadata property. Examples of special arguments include &quot;-dry_run&quot;, &quot;-tx_action&quot;, &quot;-action&quot;, &quot;-confirm/*&quot;, &quot;-arg_part_start&quot;, &quot;-arg_part_len&quot;, &quot;-res_part_start&quot;, &quot;-res_part_len&quot;. Many of them will be explained in other related sections/documents, but some will be described here:</p>
<dl> 
<dt>•</dt> 
<dd>-content_type_ARGNAME <p>This special argument can be used to describe the MIME content type of an argument, where &quot;ARGNAME&quot; is the argument name. For example, if you are creating a function that accepts data upload (in Perl):</p>  <pre> upload(data =&gt; '...', -content_type_data =&gt; 'image/jpeg');
    </pre> </dd>
</dl> <h3>Functions vs methods</h3>
<p>Since in many programming languages (like Perl 5, Python, Ruby, PHP) static functions are not that differentiated from methods, functions and methods share the same Rinci spec. But there are certain properties that can be used to declare if a function is (also) a method or not. See &quot;is_func&quot;, &quot;is_meth&quot;, &quot;is_class_meth&quot; properties below for details.</p> <h3>Multiple dispatch</h3>
<p>This specification also does not (yet) have any recommendation on how to best handle functions in languages that support multiple dispatch, like Perl 6: whether we should create multiple metadata or just one. It is more up to the tool and what you want to do with the metadata.</p> <h3>Envelope status codes</h3>
<p>In general, status codes map directly to HTTP response status codes. Below are the suggestion on which codes to use (or avoid). An asterisk (&quot;*&quot;) marks which codes are not defined in HTTP specification and introduced by this specification.</p>
<ul> <li>1xx code <p>Currently not used. Some tools like Perinci::CmdLine assumes that status code is always &quot;&gt;= 200&quot;, so you should perhaps never used status less than 200.</p> </li> <li>2xx code - success <p>200 should be used to mean success.</p> <p>201 (created) can be used to signal success when creating something.</p> <p>204 (no content) can also be used when there is no content to show. In HTTP, browsers won't clear current page if response is 206 (instead of showing a blank page if response is 200). Currently in Rinci there is no difference between 200 and 204.</p> <p>206 (partial content) can be used to signal partial content. See &quot;partial&quot; property in the &quot;result&quot; function property.</p> <p>207 (multistatus) can be used to signal partial success, for example a function which processed 5 items wanted to report that it successfully processed 2 items but failed to process the rest 3 items. For each item's statuses, you can use result metadata property &quot;results&quot;. Note: 207 is used by WebDAV. Note: When all functions instead of only some/partial items fail, you might want to return 4xx or 5xx instead of 207.</p> </li> <li>3xx code - further actions needs to be taken by user agent (caller) <p>301 (moved) can be used to redirect callers to alternate location, although this is very rare.</p> <p>304 (not modified, nothing done). Used for example by setup functions to indicate that nothing is being modified or no modifying action has been performed (see Setup::* modules in CPAN).</p> <p>331* (confirmation required). Function requires confirmation, for example if action to be taken is dangerous or requires user's attention. Confirmation message/prompt from function can be returned in the message, or in the &quot;confirm_prompt&quot; property (e.g. to provide translations). Confirmation from caller is in the form of special argument &quot;-confirm&quot; with boolean value of true (TODO: A more detailed confirmation for different actions can be specified later in the form of &quot;-confirm_XXX&quot; special arguments.) For an example of application of this, see Perinci::Tx::Manager.</p> </li> <li>4xx code - client (caller) side error <p>400 (bad request, bad arguments) should be returned when the function encounters invalid input. A function wrapper can return this code when the function arguments fail the argument schema validation (specified in the &quot;args&quot; property).</p> <p>401 (authentication required).</p> <p>403 (forbidden, access denied, authorization failed).</p> <p>404 (not found). Can be used for example by an object-retrieval functions (like get_user()) and the object is not found.</p> <p>For object-listing functions (like list_users()), when there are no users found matching the requested criteria, 200 code should still be returned with an empty result (like an empty array or hash).</p> <p>Also in general, an object-deletion function (like delete_user()) should also return 200 (or perhaps 304, but 200 is preferred) instead of 404 when the object specified to be deleted is not found, since the goal of the delete function is reached anyway.</p> <p>408 (request timeout).</p> <p>409 (conflict). Can be used for example by a create_user() function when receiving an already existing username.</p> <p>412 (precondition failed). Similar to 409, but can be used to indicate lack of resources, like disk space or bandwidth. For lacking authentication and authorization, use 401 and 403 respectively.</p> <p>413 (request range not satisfiable). When client requests partial result outside the range of available. See the &quot;partial&quot; property in &quot;result&quot; property for examples.</p> <p>429 (too many requests).</p> <p>(EXPERIMENTAL) 44x* codes are reserved for function-specific codes. Each function is free to define what each number means. However, this is not really encouraged and should only be used if necessary. Function should perhaps stick to predefined codes here. To return more detailed status, result metadata can be used.</p> <p>480* is general transaction error, e.g. transaction status is aborted so further requests for this transaction is ignored until transaction is aborted.</p> <p>484* (no such transaction).</p> </li> <li>5xx code - server (callee) side error <p>500 is the general code to use when a failure occurs during the execution of a function. for example when a delete_file() function fails to delete specified file (though in this case it can also choose to return 403 instead, which is more specific).</p> <p>501 (not implemented)</p> <p>503 (service unavailable). You can use this when service is temporarily unavailable, e.g. when system load is too high, a required service is down, etc. Users should try again at a later time.</p> <p>507 (insufficient storage)</p> <p>521 (maximum retries reached)</p> <p>531* (bad metadata) is used when there is something wrong with the metadata.</p> <p>532* (failure in recording transaction) when there is a failure in updating transaction status or in preparing/committing/rolling back the transaction.</p> <p>(EXPERIMENTAL) 54x* codes are reserved for function-specific codes. Each function is free to define what each number means. However, this is not really encouraged and should only be used if necessary. Function should perhaps stick to predefined codes here. To return more detailed status, result metadata can be used.</p> <p>Try not to use code greater than 555, as some tools use (CODE-300) for error codes that must fit in one unsigned byte (like Perinci::CmdLine).</p> </li>
</ul> <h3>is_func</h3>
<p>Bool. Specify that the function can be called as a static function (i.e. procedural, not as a method). Default is true if unspecified, but becomes false if is_meth or is_class_meth is set to true.</p>
<p>Example:</p>

<pre> # specify that function can be called a method *as well as* a static function
 is_meth =&gt; 1
 is_func =&gt; 1 # if not specified, will default to false after is_meth set to 1
</pre> <h3>is_meth</h3>
<p>Bool. Specify that the function can be called as an instance (object) method. Default is false.</p>
<p>Example:</p>

<pre> # specify that function is a method
 is_meth =&gt; 1
</pre> <h3>is_class_meth</h3>
<p>Bool. Specify that the function can be called as a class method. Examples of class methods include the constructor, but there are others. Default is false.</p>
<p>Example:</p>

<pre> # specify that function is a class method
 is_class_meth =&gt; 1
</pre> <h3>args (function property)</h3>
<p>Hash. Specify arguments. Property value is defhash of argument names and argument specification. Argument name must only contain letters, numbers, and underscores (and do not start with a number).</p>
<p>Argument specification is a hash containing these keys:</p>
<p><i>schema (argument property)</i></p>
<p>Data::Sah schema for argument value.</p>
<p><i>default</i></p>
<p>Any. Give default value for argument. This takes precedence over schema, which can also specify default value. This is useful if you want to share a common schema over several arguments but want to have different default for each argument. For example, you have a &quot;ticket_status&quot; schema. In &quot;create_ticket&quot; function you want the default &quot;status&quot; argument to be &quot;new&quot;, while in &quot;reply_ticket&quot; you want the default &quot;status&quot; to be &quot;answered&quot;.</p>
<p><i>summary (argument property)</i></p>
<p>Str. From DefHash. A one-line plaintext summary, much like the &quot;summary&quot; property in variable metadata.</p>
<p><i>req</i></p>
<p>Bool. Specify that argument is required (although its value can be undef/null). Default is false.</p>
<p><i>description (argument property)</i></p>
<p>Str. From DefHash. A longer description of marked up text, much like the &quot;description&quot; property. It is suggested to format the text to 74 columns.</p>
<p><i>tags (argument property)</i></p>
<p>Array of (str|hash). From DefHash. An array of tags, can be used by tools to categorize arguments. Not unlike the &quot;tags&quot; property.</p>
<p><i>pos</i></p>
<p>Non-negative integer. Argument position when specified in an ordered fashion, e.g. in an array. Starts from zero.</p>
<p><i>slurpy</i></p>
<p>Bool. Only relevant if <b>pos</b> is specified, specify whether argument should gobble up all remaining values in an ordered argument list into an array.</p>
<p>Old alias: &quot;greedy&quot;</p>
<p><i>greedy</i></p>
<p>Old alias for &quot;slurpy&quot;. Will be removed in Rinci 1.2.</p>
<p><i>partial (argument property)</i></p>
<p>Bool. Whether or not argument value can be sent partially. Only argument types that have a length notion can be set as partial (e.g. &quot;str&quot; where the unit is character, &quot;buf&quot; where the unit is byte, and &quot;array&quot; where the unit is element).</p>
<p>There should at most be one argument with this property set to true.</p>
<p>To send partial argument, you can use the special arguments &quot;-arg_len&quot; (total argument length), &quot;-arg_part_start&quot; (start position of the part that is being sent), &quot;-arg_part_len&quot; (length of part that is being sent). Example (in Perl):</p>

<pre> # function metadata
 {
     v =&gt; 1.1,
     summary =&gt; &quot;Upload a file&quot;,
     args =&gt; {
         name =&gt; {schema=&gt;&quot;str*&quot;, req=&gt;1},
         data =&gt; {schema=&gt;&quot;buf*&quot;, req=&gt;1, partial=&gt;1},
     },
 }
 # function usage example: send the first 10MiB of data
 upload_file(name=&gt;&quot;myvideo.mp4&quot;, data=&gt;substr($data, 0, 10_000_000),
             -arg_len        =&gt; 24_500_000,
             -arg_part_start =&gt;          0,
             -arg_part_len   =&gt; 10_000_000);
 # send the next 10MiB
 upload_file(name=&gt;&quot;myvideo.mp4&quot;, data=&gt;substr($data, 10_000_000, 10_000_000),
             -arg_len        =&gt; 24_500_000,
             -arg_part_start =&gt; 10_000_000,
             -arg_part_len   =&gt; 10_000_000);
 # send the last 4.5 MiB
 upload_file(name=&gt;&quot;myvideo.mp4&quot;, data=&gt;substr($data, 20_000_000),
             -arg_len        =&gt; 24_500_000,
             -arg_part_start =&gt; 20_000_000,
             -arg_part_len   =&gt;  4_500_000);
</pre>
<p><i>stream (argument property)</i></p>
<p>Bool. By setting this property to true, function can specify that it accepts streaming data for this argument. It is useful when argument value is large or of undetermined/infinite length. To send value as a stream, caller must send a subroutine reference (callback) instead which the function will call repeatedly until it gets undef to signify exhaustion of data.</p>
<p><i>cmdline_aliases</i></p>
<p>Hash. Specify aliases for use in command-line options (or other possibly suitable situation where arguments are parsed from command-line-like options). Keys are alias names, values are itself hashes (alias specification). Valid alias specification keys: &quot;summary&quot; (a string, optional), &quot;schema&quot; (optional, defaults to argument's schema), &quot;is_flag&quot; (bool, optional, if set to 1 then it is a shortcut for specifying &quot;schema&quot; to &quot;[&quot;bool&quot;, {&quot;is&quot;:1}]&quot;), &quot;code&quot; (a code to set argument value, optional, will be given &quot;(\%args, $val)&quot;); if not set, the default behavior is simply to set the argument value).</p>
<p><i>cmdline_on_getopt</i></p>
<p>Code. A hook that will be called when argument is specified as a command-line option. In Perl, hook will be called with a hash argument containing this key: &quot;arg&quot; (str, argument name), &quot;value&quot; (str, option value), &quot;args&quot; (hash, the argument hash defined so far).</p>
<p>This can be useful if you want to process a command-line option directly on a per-option basis instead of getting the final resulting argument value. For example (in Perl):</p>

<pre> args =&gt; {
     library =&gt; {
         schema            =&gt; ['array*' =&gt; of =&gt; 'str*'],
         cmdline_aliases   =&gt; { I =&gt; {} },
         cmdline_on_getopt =&gt; sub {
             my %args = @_;
             require lib;
             lib-&gt;import($args{value});
         },
     },
     module =&gt; {
         schema            =&gt; ['array*' =&gt; of =&gt; 'str*'],
         cmdline_aliases   =&gt; { M =&gt; {} },
         cmdline_on_getopt =&gt; sub {
             my %args = @_;
             require Module::Load;
             Module::Load::load($args{value});
         },
     },
 }
</pre>
<p>With command-line argument like this:</p>

<pre> -I dir1 -M mod1 -I dir2 -M mod2
</pre>
<p>Without any &quot;cmdline_on_getopt&quot; hooks, the function will receive this argument hash:</p>

<pre> { library =&gt; ['dir1', 'dir2'], module =&gt; ['mod1', 'mod2'] }
</pre>
<p>but there is no way to know the order of options being specified in the command-line. With the hooks, the function can load modules correctly (e.g. loading &quot;mod1&quot; won't search in &quot;dir2&quot; as that directory has not been added by -I).</p>
<p><i>completion (argument property)</i></p>
<p>Code. A code to supply argument value completion. Will be explained in the examples.</p>
<p><i>index_completion</i></p>
<p>Code. A code to supply argument element index completion. Applicable to the following argument types:</p>
<p><b>hash</b>: for completing hash pair keys. (See also &quot;element_completion&quot; for completing hash pair values).</p>
<p>See examples for how to use this property.</p>
<p><i>element_completion</i></p>
<p>Code. A code to supply argument element value completion. Applicable to the following argument types:</p>
<p><b>array</b>: for completing array element values.</p>
<p><b>hash</b>: for completing hash pair values. (See also &quot;index_completion&quot; for completing hash keys).</p>
<p>See examples for how to use this property.</p>
<p><i>is_password</i></p>
<p>Experimental. Bool. Describe that argument holds password. Programs can react to this in several ways, for example they can turn off echoing to terminal when asking value from standard input. Or they can redact values to &quot;****&quot; when logging.</p>
<p><i>cmdline_src</i></p>
<p>Str. Normally in a command-line program, command-line options and arguments will map to function arguments, e.g. &quot;--arg 2&quot; will set the &quot;foo&quot; argument to 2 and positional arguments (argument which specifies the &quot;pos&quot; property and optionally also a &quot;slurpy&quot; property with true value) will get or slurp command-line arguments.</p>
<p>In some cases, this is not convenient. When supplying larger amount of data, a complex structures, or a stream, we might want to use other sources. The &quot;cmdline_src&quot; property can be set to one of the following value for this purpose:</p>
<ul> <li>file <p>Command-line option/argument value will be treated as filename and function argument will be set to content of the file (or in the case of streaming argument, to a callback which can be used to get the file's content).</p> </li> <li>stdin <p>This means that program should get function argument from the whole standard input until EOF.</p> <p>Note that only one argument can have its source set to &quot;stdin&quot; or &quot;stdin_or_file&quot; or &quot;stdin_or_files&quot; or &quot;stdin_or_args&quot;.</p> </li> <li>stdin_or_file <p>This means that program should get argument value from content of file (the name of which is given from the first remaining command-line argument after all other arguments/options have been processed), or, if none is provided, from standard input.</p> </li> <li>stdin_or_files <p>This means that program should get argument value from content of files (the names of which are taken from the remaining command-line arguments after all other arguments/options have been processed), or, or if no command-line argument remains, from standard input. This behavior is similar to the &quot;&lt;&gt;&quot; (diamond operator) in Perl.</p> </li> <li>stdin_or_args <p>This means that program should get argument value from remaining command-line argument(s), or if no command-line argument remains, from standard input.</p> </li> <li>stdin_line <p>This means that program should get argument value from a line of standard input; newline ending will be removed from the argument value.</p> <p>Arguments with &quot;cmdline_src&quot; of &quot;stdin_line&quot; will be processed before &quot;stdin&quot;/&quot;stdin_or_file&quot;/&quot;stdin_or_files&quot;/&quot;stdin_or_args&quot;.</p> </li>
</ul>
<p>Other sources might be defined in the future.</p>
<p>TODO: Define &quot;web_src&quot; property?</p>
<p>TODO: A way to define record separator?</p>
<p><i>cmdline_prompt</i></p>
<p>Str. String to display when asking for argument value from stdin (if &quot;cmdline_src&quot; property value is &quot;stdin_line&quot;.</p>
<p>TODO: cmdline_prompt_template?</p>
<p><i>meta</i></p>
<p>Experimental. Hash. This allows specifying argument submetadata, used e.g. when dealing with forms (a form field/widget can be a subform). Value is Rinci function metadata.</p>
<p><i>element_meta</i></p>
<p>Experimental. Hash. This allows specifying argument element submetadata, used e.g. when dealing with forms (a form field/widget can contain an array of records/subforms). Value is Rinci function metadata.</p>
<p><i>deps (argument property)</i></p>
<p>Hash. This property specifies argument's dependencies to other arguments (but possibly to other things too, in the future). This is similar to function's &quot;deps (function property)&quot; property. It is a hash or dep types and values. The most important dep type is &quot;arg&quot; (dependency to another argument). Some dep types are special: &quot;all&quot;, &quot;any&quot;, &quot;none&quot;. Example:</p>

<pre> # function metadata property
 args =&gt; {
     delete =&gt; {
         schema=&gt;'bool',
     },
     force =&gt; {
         summary =&gt; 'Force deletion',
         schema =&gt; 'bool',
         deps =&gt; {arg=&gt;'delete'},
     },
     ...
 },
</pre>
<p>The above example states that argument &quot;force&quot; &quot;depends on&quot; &quot;delete&quot;. What it means (usually) is that specifying &quot;force&quot; only makes sense when &quot;delete&quot; is also specified. In a CLI context:</p>

<pre> % prog --delete --force
</pre>
<p>Specifying &quot;--force&quot; without &quot;--delete&quot; doesn't make sense.</p>
<p>To depend on any one of several arguments, use the dep type &quot;any&quot;, e.g.:</p>

<pre> # function metadata property
 args =&gt; {
     delete =&gt; {
         schema=&gt;'bool',
     },
     replace =&gt; {
         schema=&gt;'bool',
     },
     force =&gt; {
         summary =&gt; 'Force deletion',
         schema =&gt; 'bool',
         deps =&gt; {any =&gt; [
             {arg=&gt;'delete'},
             {arg=&gt;'replace'},
         ]},
     },
     ...
 },
</pre>
<p>In CLI context, this means &quot;--force&quot; can be specified when &quot;--delete&quot; or &quot;--replace&quot; is specified.</p>
<p>To depend on several arguments, use the dep type &quot;all&quot;, e.g.:</p>

<pre> # function metadata property
 args =&gt; {
     red =&gt; {
         schema=&gt;'uint',
         pos =&gt; 0,
     },
     green =&gt; {
         schema=&gt;'uint',
         pos =&gt; 1,
     },
     blue =&gt; {
         schema=&gt;'uint',
         pos =&gt; 2,
     },
     rgb16 =&gt; {
         schema =&gt; 'Use 3x16bits = 48bits to represent RGB value instead of the default 3x8 = 24bits',
         deps =&gt; {all =&gt; [
             {arg=&gt;'red'},
             {arg=&gt;'green'},
             {arg=&gt;'blue'},
         ]},
     },
     ...
 },
</pre>
<p>In CLI context, this means specifying &quot;--rgb16&quot; only makes sense when all of &quot;--ed&quot;, &quot;--green&quot;, &quot;--blue&quot; are specified.</p>
<p><i>filters</i></p>
<p>Experimental. Array of string, or code. Filters to apply before argument is converted from text and validated.</p>
<p><i>examples (argument property)</i></p>
<p>Array. Each element is sample argument values. But if it is a hash, will be assumed as a DefHash with the actual value put in the &quot;value&quot; property (so if your sample argument is a hash like &quot;{}&quot; (in JSON), you have to specify it as &quot;{&quot;value&quot;:{}, &quot;summary&quot;:&quot;Optional summary...&quot;}&quot; (in JSON).</p>
<p>Note that a Sah schema can also have an examples clause which you can use to put examples in. And Rinci function metadata also has examples property too.</p>
<p>Example function metadata and its implementation in Perl:</p>

<pre> $SPEC{multiply2} = {
     v =&gt; 1.1,
     summary =&gt; 'Multiple two numbers',
     args =&gt; {
         a =&gt; {
             summary =&gt; 'The first operand',
             description =&gt; '... a longer description ...',
             schema=&gt;['float*', {
                 examples =&gt; [1, -10, 0, 3.333],
             }],
             pos =&gt; 0,
             tags =&gt; ['category:operand'],
         },
         b =&gt; {
             summary =&gt; 'The second operand',
             description =&gt; '... a longer description ...',
             schema =&gt; 'float*',
             pos =&gt; 1,
             tags =&gt; ['category:operand'],
             examples =&gt; [
                 1, -10, 0, 3.333,
                 {value =&gt; 1e-10, summary =&gt; 'Blah blah'},
             ],
         },
         round =&gt; {
             summary =&gt; 'Whether to round result',
             description =&gt; '... a longer description ...',
             schema =&gt; [bool =&gt; {default=&gt;0}],
             pos =&gt; 2,
             tags =&gt; ['category:options'],
             cmdline_aliases =&gt; {
                 r=&gt;{},
                 R=&gt;{summary=&gt;'Equivalent to --round=0',
                     code=&gt;sub { my ($args, $val) = @_; $args-&gt;{round}=0 }},
             },
         },
     }
 };
 sub multiply2 {
     my %args = @_;
     my $res = $args{a} * $args{b};
     $res = int($res) if $round;
     [200, &quot;OK&quot;, $res];
 }
</pre>
<p>By default, without any wrapper, the function is called with a named hash style:</p>

<pre> multiply2(a=&gt;4, b=&gt;3);  # 12
</pre>
<p>But with the information from the metadata, a wrapper tool like Perinci::Sub::Wrapper is able to change the calling style to positional:</p>

<pre> multiply2(4, 3.1, 1);  # 12
</pre>
<p>A command-line tool will also enable the function to be called named options as well as positional arguments:</p>

<pre> % multiply2 --a 2 --b 3
 % multiply2 2 --b 3
 % multiply2 2 3
</pre>
<p>As mentioned earlier, &quot;cmdline_alises&quot; is parsed by command-line option parser:</p>

<pre> % multiply2 2 3.5 -r ; # equivalent to multiply2 2 3 --round
 % multiply2 2 3.5 -R ; # equivalent to multiply2 2 3 --noround (--round=0)
</pre>
<p>Aliases in &quot;cmdline_aliases&quot; are not recognized as real arguments:</p>

<pre> multiply2(a=&gt;4, b=&gt;3, r=&gt;0);  # unknown argument r
</pre>
<p>Another example (demonstrates &quot;cmdline_aliases&quot;):</p>

<pre> $SPEC{smtpd} = {
     v =&gt; 1.1,
     summary =&gt; 'Control SMTP daemon',
     args    =&gt; {
         action =&gt; {
             schema =&gt; ['str*' =&gt; {in=&gt;[qw/status start stop restart/]}],
             pos    =&gt; 0,
             req    =&gt; 1,
             cmdline_aliases =&gt; {
                 status =&gt; {
                     schema    =&gt; [bool=&gt;{is=&gt;1}],
                     summary   =&gt; 'Alias for setting action=status',
                     code      =&gt; sub { $_[0]{action} = 'status' },
                 },
                 start =&gt; {
                     schema    =&gt; [bool=&gt;{is=&gt;1}],
                     summary   =&gt; 'Alias for setting action=start',
                     code      =&gt; sub { $_[0]{action} = 'start' },
                 },
                 stop =&gt; {
                     schema    =&gt; [bool=&gt;{is=&gt;1}],
                     summary   =&gt; 'Alias for setting action=stop',
                     code      =&gt; sub { $_[0]{action} = 'stop' },
                 },
                 restart =&gt; {
                     schema    =&gt; [bool=&gt;{is=&gt;1}],
                     summary   =&gt; 'Alias for setting action=restart',
                     code      =&gt; sub { $_[0]{action} = 'restart' },
                 },
             },
         },
         force =&gt; {
             schema =&gt; 'bool',
         },
     },
 };
</pre>
<p>Another example (demonstrates <b>slurpy</b>):</p>

<pre> $SPEC{multiply_many} = {
     v =&gt; 1.1,
     summary =&gt; 'Multiple numbers',
     args    =&gt; {
         nums   =&gt; {
             schema =&gt; ['array*' =&gt; {of=&gt;'num*', min_len=&gt;1}],
             pos    =&gt; 0,
             slurpy =&gt; 1
         },
     },
 };
 sub multiply_many {
     my %args = @_;
     my $nums = $args{nums};
     my $ans = 1;
     $ans *= $_ for @$nums;
     [200, &quot;OK&quot;, $ans];
 }
</pre>
<p>After wrapping, in positional mode it can then be called:</p>

<pre> multiply_many(2, 3, 4);  # 24
</pre>
<p>which is the same as (in normal named-argument style):</p>

<pre> multiply_many(nums =&gt; [2, 3, 4]);  # 24
</pre>
<p>In command-line:</p>

<pre> % multiply-many 2 3 4
</pre>
<p>in addition to the normal:</p>

<pre> % multiply-many --nums '[2, 3, 4]'
</pre>
<p><b>completion</b>. This argument specification key specifies how to complete argument value (e.g. in shell or Riap::HTTP) and is supplied an anonymous function as value. The function will be called with arguments: word=&gt;... (which is the formed word so far, ci=&gt;0|1 (whether completion should be done case-insensitively). The function should return an array containing a list of possible candidates, or a hash containing these keys: &quot;completion&quot; (array, list of possible candidates) and extra keys for formatting hints e.g. &quot;is_path&quot; (bool, whether the list of completion is path-like, meaning it can be traversed/dug to multiple levels) &quot;path_sep&quot; (string, path separator character), &quot;type&quot; (string, either &quot;filename&quot;, &quot;env&quot;, or other types). For an example of implementation for this, see Perinci::Sub::Complete in Perl which provides tab completion for argument values. Example:</p>

<pre> $SPEC{delete_user} = {
     v =&gt; 1.1,
     args =&gt; {
         username =&gt; {
             schema     =&gt; 'str*',
             pos        =&gt; 0,
             completion =&gt; sub {
                 my %args = @_;
                 my $word = $args{word} // &quot;&quot;;
                 # find users beginning with $word
                 local $CWD = &quot;/home&quot;;
                 return [grep {-d &amp;&amp; $_ ~~ /^\Q$word/} &lt;*&gt;];
             },
         },
         force =&gt; {schema=&gt;[bool =&gt; {default=&gt;0}]},
     },
 };
</pre>
<p>When &quot;delete_user&quot; is executed over the command line and the Tab key is pressed:</p>

<pre> $ delete-user --force --username fo&lt;tab&gt;
 $ delete-user fo&lt;tab&gt;
</pre>
<p>then <b>bash</b> will try to complete with usernames starting with &quot;fo&quot;.</p>
<p><b>element_completion</b>. This is like <b>completion</b>, but for array or hash elements. Argument type must be &quot;array&quot; or &quot;hash&quot;. Example for array:</p>

<pre> $SPEC{delete_users} = {
     v =&gt; 1.1,
     args =&gt; {
         usernames =&gt; {
             schema     =&gt; ['array*' =&gt; of =&gt; 'str*'],
             req        =&gt; 1,
             pos        =&gt; 0,
             slurpy     =&gt; 1,
             element_completion =&gt; sub {
                 my %args = @_;
                 my $word = $args{word} // &quot;&quot;;
                 # find users beginning with $word
                 local $CWD = &quot;/home&quot;;
                 my $res = [grep {-d &amp;&amp; $_ ~~ /^\Q$word/} &lt;*&gt;];
                 # exclude users already mentioned by user
                 my $ary = $args{args}{usernames};
                 $res = [grep {!($_ ~~ @$ary)}] @$res;
                 return $res;
             },
         },
     },
 };
</pre>
<p>When &quot;delete_users&quot; is executed over the command line:</p>

<pre> $ delete-users c&lt;tab&gt; ; # will complete with all users beginning with c
 $ delete-users charlie c&lt;tab&gt; ; # will complete with users but exclude charlie
 $ delete-users charlie chucky &lt;tab&gt; ; # and so on
</pre>
<p>Example for hash (as well as <b>index_completion</b> property to complete hash keys):</p>

<pre> $SPEC{create_file} = {
     v =&gt; 1.1,
     args =&gt; {
         filename =&gt; {
             schema =&gt; 'str*',
             req =&gt; 1,
             pos =&gt; 0,
         },
         content =&gt; {
             schema =&gt; 'buf*',
             req =&gt; 1,
             pos =&gt; 1,
         },
         mode =&gt; {
             summary =&gt; 'Permission mode',
             schema =&gt; 'posint*',
         },
         extra_attrs =&gt; {
             'x.name.is_plural' =&gt; 1,
             'x.name.singular' =&gt; 'extra_attr',
             schema     =&gt; ['hash*' =&gt; of =&gt; 'str*'],
             index_completion =&gt; sub {
                 # complete with list of known attributes
                 my %args = @_;
                 require Complete::Util;
                 Complete::Util::complete_array_elem(
                     word =&gt; $args{word},
                     array =&gt; [qw/mtime ctime owner group/],
                 );
             },
             element_completion =&gt; sub {
                 my %args = @_;
                 my $word  = $args{word} // &quot;&quot;;
                 my $index = $args{index};
                 if ($index eq 'owner') {
                     require Complete::Unix;
                     return Complete::Unix::complete_user(word=&gt;$word);
                 } elsif ($index eq 'group') {
                     require Complete::Unix;
                     return Complete::Unix::complete_group(word=&gt;$word);
                 } else {
                     return undef;
                 }
             },
         },
     },
 };
</pre>
<p>When &quot;create_file&quot; is executed over the command line:</p>

<pre> $ create-file file1 &quot;hello filesystem&quot; --extra-attr &lt;tab&gt;; # will complete with list of known attributes
 $ create-file file1 &quot;hello filesystem&quot; --extra-attr owner=&lt;tab&gt;; # will complete with list of Unix users
</pre> <h3>args_rels</h3>
<p>Hash. This property is used to expression relationships between arguments. The value is actually Sah schema hash clause set (see hash type in Sah::Type). The arguments are represented as a hash, and you can use the various Sah clauses to express relationships between the arguments (hash keys) because the Sah hash type supports such clauses, e.g. &quot;choose_one&quot;, &quot;choose_all&quot;, &quot;req_one&quot;, &quot;req_all&quot;, &quot;dep_any&quot;, &quot;dep_all&quot;, &quot;req_dep_any&quot;, &quot;req_dep_all&quot;.</p>
<p>Examples:</p>

<pre> args_rels =&gt; {
     choose_one =&gt; ['delete', 'add', 'edit'],
     choose_all =&gt; ['red', 'green', 'blue'],
 }
</pre>
<p>The above example says that only one of &quot;delete&quot;, &quot;add&quot;, &quot;edit&quot; can be specified. And if any of &quot;red&quot;, &quot;green&quot;, &quot;blue&quot; is specified then all must be specified. In CLI context this translates to:</p>

<pre> % prog --delete item
 % prog --delete --add item ; # error, both --delete and --add specified
 % prog --red 255 --green 255 --blue 0
 % prog --red 255 --blue 0 ; # error, --green is missing
</pre>
<p>Another example:</p>

<pre> XXX
</pre> <h3>args_as</h3>
<p>Str. Specify in what form the function expects the arguments. The value is actually implementation-specific since it describes the function implementation. For example in Perinci for Perl, these values are recognized: &quot;array&quot;, &quot;hash&quot;, &quot;arrayref&quot;, &quot;hashref&quot;. This property is useful for wrapper to be able to convert one form to another.</p>
<p>The default value is also left to the implementation.</p>
<p>For interimplementation communication (e.g. via Riap::HTTP or Riap::TCP), named arguments are always used so this property is irrelevant.</p> <h3>result</h3>
<p>DefHash. Specify function return value. It is a defhash containing keys:</p>
<ul> <li>summary (result property) <p>From DefHash. Like the &quot;summary&quot; property in variable metadata.</p> </li> <li>description (result property) <p>From DefHash. Like the &quot;description&quot; property. Suggested to be formatted to 78 columns.</p> </li> <li>schema (result property) <p>A Sah schema to validate the result (the third element in the envelope result). This schema should only be tested if status is 200. See also: &quot;statuses&quot;.</p> </li> <li>statuses <p>Hash. Can be used to specify different result schema for different statuses. For example:</p>  <pre> statuses =&gt; {
     206 =&gt; {
         schema =&gt; 'str*',
     },
 }
    </pre> </li> <li>stream (result property) <p>Bool. Specify that function returns streaming output. Note that function can also signify streaming output by setting result metadata property &quot;stream&quot; to true.</p> <p>Function must then return a subroutine reference (callback) as its actual result which the caller can call repeatedly until it gets undef to signify exhaustion.</p> </li> <li>partial (result property) <p>Bool. If set to true, specify that it is possible to request partial result. An example is in a function that reads contents from (potentially large) files:</p>  <pre> # function metadata
 {
     v =&gt; 1.1,
     summary =&gt; 'Read file contents',
     args =&gt; {
         name =&gt; {
             summary =&gt; 'File name',
             schema  =&gt; 'str*',
             req     =&gt; 1,
         },
     },
     result =&gt; {schema=&gt;'buf*', partial=&gt;1},
 }
 # example function usage: request to read first 10MiB of file content,
 # -result_part_start defaults to 0.
 my $res = read_file(name=&gt;'myvideo.mp4', -res_part_len=&gt;10000000);
 # =&gt; [206, &quot;Partial content&quot;, &quot;data...&quot;, {len=&gt;24500000, part_start=&gt;0, part_len=&gt;10000000}]
 # request the next 10MiB
 my $res = read_file(name=&gt;'myvideo.mp4', -res_part_start=&gt;10000000, -res_part_len=&gt;10000000);
 # =&gt; [206, &quot;Partial content&quot;, &quot;data...&quot;, {len=&gt;24500000, part_start=&gt;10000000, part_len=&gt;10000000}]
 # request the next 10MiB, since this actual file size is only 24500000,
 # function should return 416 status
 my $res = read_file(name=&gt;'myvideo.mp4', -res_part_start=&gt;20000000, -res_part_len=&gt;10000000);
 # =&gt; [416, &quot;Request range not satisfiable, file size is only 24500000&quot;]
 # request the next 4.5MiB, this time succeeds
 my $res = read_file(name=&gt;'myvideo.mp4', -res_part_start=&gt;20000000, -res_part_len=&gt;4500000);
 # =&gt; [206, &quot;Partial content&quot;, &quot;data...&quot;, {len=&gt;24500000, part_start=&gt;20000000, part_len=&gt;4500000}]
    </pre> <p>Partial result request to a function which does not support partial result might have the effect of the whole content being returned (status 200) or status 416.</p> </li>
</ul>
<p>Note that since functions normally return enveloped result, instead of returning:</p>

<pre> RESULT
</pre>
<p>your functions normally have to return an enveloped result:</p>

<pre> [STATUS, MESSAGE, RESULT, METADATA]
</pre>
<p>Examples:</p>

<pre> # result is an integer
 result =&gt; {schema =&gt; 'int*'}
 # result is an integer starting from zero
 result =&gt; {schema =&gt; ['int*' =&gt; {ge=&gt;0}]}
 # result is an array of records
 result =&gt; {
     summary =&gt; 'Matching addressbook entries',
     schema =&gt; ['array*' =&gt; {
         summary =&gt; 'blah blah blah ...',
         of      =&gt; ['hash*' =&gt; {allowed_keys=&gt;[qw/name age address/]} ]
     }]
 }
</pre> <h3>result_naked</h3>
<p>Bool. If set to true, specify that function does not envelope its results. The default is false, to encourage functions to create envelopes. However, wrapper should be able to create or strip envelope if needed. For example, if you have &quot;traditional&quot; functions which does not do envelopes, you can set this property to true, and the wrapper can generate the envelope for the functions.</p> <h3>examples (function property)</h3>
<p>Array. This property allows you to put examples in a detailed and structured way, as an alternative to putting everything in &quot;description&quot;.</p>
<p>Each example is a defhash, it specifies what arguments are used, what the results are, and some description. It can be used when generating API/usage documentation, as well as for testing data. It can also be used for testing (function will be run with specified arguments and the result will be matched against expected result). Known properties:</p>
<ul> <li>args (function example property) <p>Hash. Arguments used to produce result. Can be converted to &quot;argv&quot; by tool, e.g. when displaying command-line examples.</p> </li> <li>argv <p>Array. An alternative to &quot;args&quot;, for example when function is run from the command-line. Can be converted to &quot;args&quot; most of the time when wanting to display examples in Perl instead of command-line.</p> </li> <li>src <p>Str. An alternative to &quot;args&quot; or &quot;argv&quot;, to provide raw source code. See also: &quot;src_plang&quot;. This can be used to show more general examples. For example, you can show how a function is used in an expression or code block, or how a command-line program is used in a shell script.</p> <p>Exactly one of &quot;args&quot;, &quot;argv&quot;, or &quot;src&quot; must be specified.</p> </li> <li>src_plang <p>Str. The programming language the examples source code &quot;src&quot; is written in. Valid values include: &quot;perl&quot;, &quot;bash&quot;.</p> <p>Command-line interface tools will typically only show examples written in &quot;bash&quot; or other shells, while Perl module tools will typically only show &quot;perl&quot; examples.</p> <p>Required if &quot;src&quot; is specified.</p> </li> <li>status <p>Int. Status from envelope. If unspecified, assumed to be 200.</p> </li> <li>result <p>Any. Expected result.</p> </li> <li>env_result <p>Array. Expected enveloped result.</p> </li> <li>naked_result <p>Any. Expected naked result (payload).</p> </li> <li>summary (function example property) <p>From DefHash. A one-line summary of the example You should describe, in one phrase or sentence, what the example tries to demonstrate. You can skip the summary if the example is pretty basic or things are already clear from the &quot;args&quot; alone.</p> </li> <li>description (function example property) <p>From DefHash. Longer marked up text about the example (e.g. discussion or things to note), suggested to be formatted to 72 columns.</p> </li> <li>tags (function example property) <p>From DefHash.</p> </li> <li>test <p>Bool. Defaults to true. Whether to actually test example or not. Examples are by default run as tests by a test module (e.g. Perl module Test::Rinci. Setting this to 0 disables this example from being included in a test.</p> <p>TODO: more detailed testing instruction (e.g. only test in release candidate, or under certain environment flag, etc).</p> </li>
</ul>
<p>Example:</p>

<pre> # part of metadata for Math::is_prime function
 examples =&gt; [
     {
         args =&gt; {num=&gt;10},
         result =&gt; 0,
         # summary no needed here, already clear.
     },
     {
         args =&gt; {},
         result =&gt; 400,
         summary =&gt; 'Num argument is required',
     },
     {
         argv =&gt; [-5],
         result =&gt; 1,
         summary =&gt; 'Also works for negative integers',
     },
 ],
</pre>
<p>Another example demonstrating &quot;src&quot; for a function called &quot;list_countries&quot;:</p>

<pre> examples =&gt; [
     {
         src =&gt; 'for c in `list-countries`; do wget http://flags.org/country/$c; done',
         src_plang =&gt; 'bash',
     },
     {
         src =&gt; &lt;&lt;'EOT',
 my $res = list_countries(detail =&gt; 1, sort=&gt;['-popsize']);
 die &quot;Can't list countries: $res-&gt;[0] - $res-&gt;[1]&quot; unless $res-&gt;[0] == 200;
 my $i = 0;
 for my $c (@{ $res-&gt;[2] }) { $i++; say &quot;$i. $_-&gt;{name}'s population: $_-&gt;{popsize}&quot;;
 EOT
         src_plang =&gt; 'perl',
     },
 ],
</pre> <h3>features</h3>
<p>DefHash. Allows functions to express their features. Each hash key contains feature name, which must only contain letters/numbers/underscores.</p>
<p>Below is the list of defined features. New feature names may be defined by extension.</p>
<ul> <li>reverse <p>Bool. Default: false. If set to true, specifies that function supports reverse operation. To reverse, caller can add special argument &quot;-reverse&quot;. For example:</p>  <pre> $SPEC{triple} = {
     v =&gt; 1.1,
     args     =&gt; {num=&gt;{schema=&gt;'num*'}},
     features =&gt; {reverse=&gt;1}
 };
 sub triple {
     my %args = @_;
     my $num  = $args{num};
     [200, &quot;OK&quot;, $args{-reverse} ? $num/3 : $num*3];
 }
 triple(num=&gt;12);              # =&gt; 36
 triple(num=&gt;12, -reverse=&gt;1); # =&gt;  4
    </pre> </li> <li>tx <p>Hash. Default is none. Specify transactional support, as specified in Rinci::Transaction. Value is a hash containing these keys: &quot;v&quot; (int, protocol version, default if not specified is 1).</p> <p>Please see Rinci::Transaction for more details on transaction.</p> </li> <li>dry_run <p>Bool, or hash. If set to a true value, specifies that function supports dry-run (simulation) mode. Can also be set to a hash like this: &quot;&lt;{default=&quot;1}&gt;&gt; to mean that function supports dry-run and the default is dry-run mode. Example:</p>  <pre> use Log::ger;
 $SPEC{rmre} = {
     summary  =&gt; 'Delete files in curdir matching a regex',
     args     =&gt; {re=&gt;{schema=&gt;'str*'}},
     features =&gt; {dry_run=&gt;1}
 };
 sub rmre {
     my %args    = @_;
     my $re      = qr/$args{re}/;
     my $dry_run = $args{-dry_run};
     opendir my($dir), &quot;.&quot;;
     while (my $f = readdir($dir)) {
         next unless $f =~ $re;
         log_info &quot;Deleting $f ...&quot;;
         next if $dry_run;
         unlink $f;
     }
     [200, &quot;OK&quot;];
 }
    </pre> <p>The above Perl function delete files, but if passed argument &quot;-dry_run&quot; =&gt; 1 (simulation mode), will not actually delete files, only display what files match the criteria and would have be deleted.</p> <p>Specifying a function as supporting dry_run means, among others:</p> </li>
</ul> <dl> 
<dt>•</dt> 
<dd>If dry_run is requested, function will have no side effects <p>It will behave like a pure function, and thus have the properties of a pure function.</p> </dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>pure <p>Bool. Default: false. If set to true, specifies that function is &quot;pure&quot; and has no &quot;side effects&quot; (these are terms from functional programming / computer science). Having a side effect means changing something, somewhere (e.g. setting the value of a global variable, modifies its arguments, writing some data to disk, changing system date/time, etc.) Specifying a function as pure means, among others:</p> </dd>
</dl> <ul> <li>it can safely be inculded in transaction without recording in journal;</li> <li>it can safely be included during dry run;</li>
</ul> 
<ul> <li>immutable <p>Bool. Default is false. If set to true, specifies that function always returns the same result when given the same argument values. This enables optimization like memoization. An example of an immutable function is &quot;sub { $_[0]+$_[1] }&quot; where its results only depend on the arguments. Example of a mutable function would be rand() or read() that reads contents from a file.</p> </li> <li>idempotent <p>Bool. Default is false. If set to true, specifies that function is idempotent. Idempotency means that repeated invocation of a function (each with the same arguments) will have the same effect as a single invocation. In other words, extra invocation will not have any effect.</p> <p>Some operations, like reading a database row or a file's content, is inherently idempotent (or to be exact nullipotent). Another example is setting or updating an entity to some specific value, or deleting some entity. Repeated invocation of the operation will still sets the entity to the same value, or still deletes the entity.</p> <p>Some other operations are inherently non-idempotent, for example sending an email. Repeated invocation will cause multiple emails to be sent.</p> <p>Yet some other operations are non-idempotent, but can be made idempotent simply by checking whether the target object(s) has (have) reached the final desired state, (optionally additionally also checking whether they are in the correct original state to begin with). For example, a function that renames a file can record the original file that was renamed (its MD5 checksum, size, or what not) or perhaps record the action in a history database or flag file, and refuse to rename again if the file to be renamed is not the original file.</p> </li> <li>check_arg <p>Bool. Default is false. If set to true, specifies that function supports the action of checking only a single argument. Usually useful when doing form processing, where we want to check only a single form field (function argument). To check a single argument, one passes &quot;-action&quot; special argument with the value of &quot;check_arg&quot; and also passes the argument she wants to check. Function should check that argument and immediately return 200 status upon success, or 400 upon validation failure.</p> </li>
</ul> <h3>deps (function property)</h3>
<p>Hash. This property specifies function's dependencies to various things. It is a hash of dep types and values. Some dep types are special: &quot;all&quot;, &quot;any&quot;, and &quot;none&quot;.</p>

<pre> deps =&gt; {
     DEPTYPE =&gt; DEPVALUE,
     ...,
     all =&gt; [
         {DEPTYPE=&gt;DEPVALUE, ...},
         ...,
     },
     any =&gt; [
         {DEPTYPE =&gt; DEPVALUE, ...},
         ...,
     ],
     none =&gt; [
         {DEPTYPE =&gt; DEPVALUE, ...},
         ....,
     ],
 }
</pre>
<p>A dependency can be of any type: another function, environment variables, programs, OS software packages, etc. It is up to the dependency checker library to make use of this information.</p>
<p>For the dependencies to be declared as satisfied, all of the clauses must be satisfied.</p>
<p>Below is the list of defined dependency types. New dependency type may be defined by an extension.</p>
<ul> <li>env <p>Str. Require that an environment variable exists and is true, where true is in the Perl sense (not an empty string or &quot;0&quot;; &quot; &quot; and &quot;0.0&quot; are both true). Example:</p>  <pre> env =&gt; 'HTTPS'
    </pre> </li> <li>prog <p>Str of defhash. Require that a program exists and is executable. If STR doesn't contain path separator character '/' it will be searched in PATH. Windows filesystem should also use Unix-style path, e.g. &quot;C:/Program Files/Foo/Bar.exe&quot;.</p>  <pre> prog =&gt; 'rsync'   # any rsync found on PATH
 prog =&gt; '/bin/su' # won't accept any other su
    </pre> <p>As an alternative to just a string, the dep value can also be a defhash. Currently known properties for the defhash: &quot;name&quot; (program name or path, str, required), &quot;path&quot; (program path, str, optional), &quot;min_version&quot; (minimum version, dotted number version str, optional).</p> </li> <li>pkg <p>Str. Specify dependency on a Riap package. STR must be a valid Riap package URI string. Checker can check that requesting &quot;info&quot; on this URI succeeds and the type is indeed &quot;package&quot;. Example:</p>  <pre> pkg =&gt; '/Foo/'
    </pre> </li> <li>func <p>Str. Specify dependency on a Riap function. STR must be a valid Riap function URI string. Checker can check that requesting &quot;info&quot; on this URI succeeds and the type is indeed &quot;package&quot;. Example:</p>  <pre> pkg =&gt; '/Foo/somefunc'
 pkg =&gt; 'http://gudangapi.com/ga/list_ubuntu_releases'
    </pre> </li> <li>code <p>Code. Require that anonymous function returns a true value after called, where the notion of true depends on the host language. Example in Perl:</p>  <pre> code =&gt; sub {$&gt;}  # i am not being run as root
    </pre> <p>Example in Ruby:</p>  <pre> &quot;code&quot; =&gt; Proc.new { Process.euid &gt; 0 }  # i am not being run as root
    </pre> </li> <li>tmp_dir <p>Bool. If set to 1, specify that function requires temporary directory. Caller should provide path to this using special argument &quot;-tmp_dir&quot;.</p> </li> <li>trash_dir <p>Bool. If set to 1, specify that function requires trash directory. Trash is not unlike a temporary directory. Caller should provide path to trash directory using special argument &quot;-trash_dir&quot;.</p> <p>Trash directory can be provided, e.g. by transaction manager (see Rinci::Transaction).</p> </li> <li>all <p>Array of deps. A &quot;meta&quot; type that allows several dependencies to be joined together in a logical-AND fashion. All dependency hashes must be satisfied. For example, to declare a dependency to several programs and an environment variable:</p>  <pre> all =&gt; [
     {prog =&gt; 'rsync'},
     {prog =&gt; 'tar'},
     {env  =&gt; 'FORCE'},
 ],
    </pre> </li> <li>any <p>Array of deps. Like &quot;all&quot;, but specify a logical-OR relationship. Any one of the dependencies will suffice. For example, to specify requirement to alternative Perl modules:</p>  <pre> or =&gt; [
     {perl_module =&gt; 'HTTP::Daemon'},
     {perl_module =&gt; 'HTTP::Daemon::SSL'},
 ],
    </pre> </li> <li>none <p>Array of deps. Specify that none of the dependencies must be satisfied for this type to be satisfied. Example, to specify that the function not run under SUDO or by root:</p>  <pre> none =&gt; [
     {env  =&gt; 'SUDO_USER'   },
     {code =&gt; sub {$&gt; != 0} },
 ],
    </pre> <p>Note that the above is not equivalent to below:</p>  <pre> none =&gt; [
     {env =&gt; 'SUDO_USER', code =&gt; sub {$&gt; != 0} },
 ],
    </pre> <p>which means that if none or only one of 'env'/'code' is satisfied, the whole dependency becomes a success (since it is negated by 'none'). Probably not what you want.</p> </li>
</ul>
<p>If you add a new language-specific dependency type, please prefix it with the language code, e.g. &quot;perl_module&quot;, &quot;perl_func&quot;, &quot;ruby_gem&quot;, &quot;python_egg&quot;. These dependency types have also been defined by some existing tools: &quot;deb&quot; (dependency to a Debian package), &quot;rpm&quot; (dependency to an RPM package), &quot;js_url&quot; (loading a remote JavaScript script URL), &quot;file&quot; (existence of a), &quot;perl_run_func&quot; (running a Perl subroutine and getting a successful enveloped result). Some of these might be declared as part of the core dependency types in the future.</p> <h2>FAQ</h2> <h3>What is the difference between &quot;summary&quot; or &quot;description&quot; in the Sah schema and arg specification?</h3>
<p>Example:</p>

<pre> {
     args =&gt; {
         src =&gt; {
             summary =&gt; &quot;Source path&quot;,
             description =&gt; &quot;...&quot;,
             schema =&gt; [&quot;str*&quot;, {
                 summary =&gt; &quot;...&quot;,
                 description =&gt; &quot;...&quot;,
                 ...
             }],
             ...
         },
         dest =&gt; {
             summary =&gt; &quot;Target path&quot;,
             description =&gt; &quot;...&quot;,
             schema =&gt; [&quot;str*&quot;, {
                 summary =&gt; &quot;...&quot;,
                 description =&gt; &quot;...&quot;,
                 ...
             }],
             ...
         },
         ...
     },
 }
</pre>
<p>As you can see, each argument has a &quot;summary&quot; and &quot;description&quot;, but the schema for each argument also has a &quot;summary&quot; and &quot;description&quot; schema clauses. What is the difference and which should be put into which?</p>
<p>The argument specification's &quot;summary&quot; (and &quot;description&quot;) describe the argument itself, in this example it says that &quot;src&quot; means &quot;The source path&quot; and &quot;dest&quot; means &quot;The target path&quot;. The argument schema's &quot;summary&quot; (and &quot;description&quot;) describe the data type and valid values. In this example it could say, e.g., &quot;a Unix-path string with a maximum length of 255 characters&quot;. In fact, &quot;src&quot; and &quot;dest&quot; are probably of the same type (&quot;Unix path&quot;) and can share schema.</p>

<pre> {
     ...
     args =&gt; {
         src =&gt; {
             ...
             schema =&gt; &quot;unix_path&quot;,
         },
         dest =&gt; {
             ...
             schema =&gt; &quot;unix_path&quot;,
         },
         ...
     },
 }
</pre> <h3>What is the difference between setting req=&gt;1 in the argument specification and req=&gt;1 in schema?</h3>
<p>Example:</p>

<pre> # Note: remember that in Sah, str* is equivalent to [str =&gt; {req=&gt;1}]
 args =&gt; {
     a =&gt; {         schema=&gt;&quot;str&quot;  },
     b =&gt; {         schema=&gt;&quot;str*&quot; },
     c =&gt; { req=&gt;1, schema=&gt;&quot;str&quot;  },
     d =&gt; { req=&gt;1, schema=&gt;&quot;str*&quot; },
 }
</pre>
<p>In particular look at &quot;b&quot; and &quot;c&quot;. &quot;b&quot; is not a required argument (no req=&gt;1 in the argument spec) but if it is specified, than it cannot be undef/null (since the schema says [str=&gt;{req=&gt;1}], a.k.a &quot;str*&quot;). On the other hand, &quot;c&quot; is a required argument (req=&gt;1 in the argument spec) but you can specify undef/null as the value. The following are valid:</p>

<pre> func(c=&gt;undef, d=&gt;1);
</pre>
<p>But the following are not:</p>

<pre> func(b=&gt;1, d=&gt;1);  # c is not specified
 func(b=&gt;undef, c=&gt;1, d=&gt;1);  # b has undef value
 func(b=&gt;1, c=&gt;1, d=&gt;undef);  # d has undef value
</pre> <h3>Should I add a new metadata property, or add a new feature name to the &quot;features&quot; property, or add a new dependency type to the &quot;deps&quot; property?</h3>
<p>If your property describes a dependency to something, it should definitely be a new dependency type. If your property only describes what the function can do and does not include any wrapper code, then it probably goes into &quot;features&quot;. Otherwise, it should probably become a new metadata property.</p>
<p>For example, if you want to declare that your function can only be run under a certain moon phase (e.g. full moon), it should definitely go as a new dependency type, so it becomes: deps =&gt; { moon_phase =&gt; 'full' }.</p>
<p>Another example, &quot;reverse&quot; is a feature name, because it just states that if we pass &quot;-reverse&quot; =&gt; 1 special argument to a reversible function, it can do a reverse operation. It doesn't include any wrapper code, all functionality is realized by the function itself. On the other hand, &quot;timeout&quot; is a metadata property because it involves adding adding some wrapping code (a timeout mechanism, e.g. an <b>eval()</b> block and <b>alarm()</b> in Perl).</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Rinci&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Rinci&gt;.</p> <h2>SEE ALSO</h2>
<p>Related specifications: Sah, HTTP/1.1 (RFC 2068)</p>
<p>Rinci</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>CONTRIBUTING</h2>
<p>To contribute, you can send patches by email/via RT, or send pull requests on GitHub.</p>
<p>Most of the time, you don't need to build the distribution yourself. You can simply modify the code, then test via:</p>

<pre> % prove -l
</pre>
<p>If you want to build the distribution (e.g. to try to install it locally on your system), you can install Dist::Zilla, Dist::Zilla::PluginBundle::Author::PERLANCAR, Pod::Weaver::PluginBundle::Author::PERLANCAR, and sometimes one or two other Dist::Zilla- and/or Pod::Weaver plugins. Any additional steps required beyond that are considered a bug and can be reported to me.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013, 2012 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Rinci&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p>
