---
title: "erl_call(1)"
name: "erl_call"
section: "1"
letter: "e"
url: "/docs/linux/man/1-erl_call/"
description: "erl_call – Call/start a distributed Erlang node"
---

<p>erl_call – Call/start a distributed Erlang node</p> <h2>DESCRIPTION</h2>
<p><i>erl_call</i> makes it possible to start and/or communicate with a distributed Erlang node. It is built on the <i>Erl_Interface</i> library as an example application. Its purpose is to use a Unix shell script to interact with a distributed Erlang node. It performs all communication with the Erlang <i>rex server</i>, using the standard Erlang RPC facility. It does not require any special software to be run at the Erlang target node.</p>

<p>The main use is to either start a distributed Erlang node or to make an ordinary function call. However, it is also possible to pipe an Erlang module to <i>erl_call</i> and have it compiled, or to pipe a sequence of Erlang expressions to be evaluated (similar to the Erlang shell).</p>

<p>Options, which cause <i>stdin</i> to be read, can be used with advantage, as scripts from within (Unix) shell scripts. Another nice use of <i>erl_call</i> could be from (HTTP) CGI-bin scripts.</p>
 <h3>erl_call &lt;options&gt;</h3>
<p>Starts/calls Erlang.</p>

<p>Each option flag is described below with its name, type, and meaning.</p>
<p>-a [Mod [Fun [Args]]]]</p>
<p>( <i>Optional.</i>) Applies the specified function and returns the result. <i>Mod</i> must be specified. However, <i>start</i> and <i>[]</i> are assumed for unspecified <i>Fun</i> and <i>Args</i>, respectively. <i>Args</i> is to be in the same format as for <i>erlang:apply/3</i> in <i>ERTS</i> except only a subset of all terms are allowed. The allowed term types are: <i>list</i> (and <i>string</i> representation of list, that is &quot;example&quot;), <i>tuple</i>, <i>atom</i> and <i>number</i>.</p><p>Notice that this flag takes exactly one argument, so quoting can be necessary to group <i>Mod</i>, <i>Fun</i>, and <i>Args</i> in a manner dependent on the behavior of your command shell.</p>

 <p>-address [Hostname:]Port</p>
<p>(One of <i>-n</i>, <i>-name</i>, <i>-sname</i> or <i>-address</i> is required.) <i>Hostname</i> is the hostname of the machine that is running the peer node that <i>erl_call</i> will communicate with. The default hostname is the hostname of the local machine. <i>Port</i> is the port number of the node that <i>erl_call</i> will communicate with. The <i>-address</i> flag cannot be combined with any of the flags <i>-n</i>, <i>-name</i>, <i>-sname</i> or <i>-s</i>.</p><p>The <i>-address</i> flag is typically useful when one wants to call a node that is running on machine without an accessible epmd instance.</p>

 <p>-c Cookie</p>
<p>( <i>Optional.</i>) Use this option to specify a certain cookie. If no cookie is specified, the <i>~/.erlang.cookie</i> file is read and its content is used as cookie. The Erlang node we want to communicate with must have the same cookie.</p> <p>-d</p>
<p>( <i>Optional.</i>) Debug mode. This causes all I/O to be output to the <i>~/.erl_call.out.Nodename</i> file, where <i>Nodename</i> is the node name of the Erlang node in question.</p> <p>-e</p>
<p>( <i>Optional.</i>) Reads a sequence of Erlang expressions, separated by comma (<i>,</i>) and ended with a full stop (<i>.</i>), from <i>stdin</i> until EOF (Control-D). Evaluates the expressions and returns the result from the last expression. Returns <i>{ok,Result}</i> on success.</p> <p>-fetch_stdout</p>
<p>( <i>Optional.</i>) Executes the code, specified with the <i>-a</i> or <i>-e</i> option, in a new process that has a group leader that forwards all stdout (standard output) data so that it is printed to stdout of the <i>erl_call</i> process. This means that stdout data that are written during the execution of the called code, by the code and by descendant processes, will be forwarded (given that the group leader has not been changed by a call to <i>erlang:group_leader/2</i>).</p><p>The printed data is UTF-8 encoded.</p>

<p>This option is only relevant combined with the <i>-a</i> or <i>-e</i> option.</p>

<p>See the documentation of the I/O protocol for more information about the group leader concept.</p>

<p><b>NOTE: </b>This option only works when <i>erl_call</i> is interacting with a node with a version greater or equal to OTP-24.</p>

 <p>-h HiddenName</p>
<p>( <i>Optional.</i>) Specifies the name of the hidden node that <i>erl_call</i> represents.</p> <p>-m</p>
<p>( <i>Optional.</i>) Reads an Erlang module from <i>stdin</i> and compiles it.</p> <p>-n Node</p>
<p>(One of <i>-n</i>, <i>-name</i>, <i>-sname</i> or <i>-address</i> is required.) Has the same meaning as <i>-name</i> and can still be used for backward compatibility reasons.</p> <p>-name Node</p>
<p>(One of <i>-n</i>, <i>-name</i>, <i>-sname</i> or <i>-address</i> is required.) <i>Node</i> is the name of the peer node to be started or communicated with. It is assumed that <i>Node</i> is started with <i>erl -name</i>, which means that fully qualified long node names are used. If option <i>-s</i> is specified, an Erlang node will (if necessary) be started with <i>erl -name</i>.</p> <p>-no_result_term</p>
<p>( <i>Optional.</i>) Do not print the result term. This option is only relevant together with the options <i>-a</i> and <i>-e</i>.</p> <p>-q</p>
<p>( <i>Optional.</i>) Halts the Erlang node specified with switch <i>-n</i>. This switch overrides switch <i>-s</i>.</p> <p>-r</p>
<p>( <i>Optional.</i>) Generates a random name of the hidden node that <i>erl_call</i> represents.</p> <p>-R</p>
<p>( <i>Optional.</i>) Request a dynamic random name, of the hidden node that <i>erl_call</i> represents, from the peer node. Supported since OTP 23. Prefer <i>-R</i> over <i>-r</i> when doing repeated requests toward the same peer node.</p> <p>-s</p>
<p>( <i>Optional.</i>) Starts a distributed Erlang node if necessary. This means that in a sequence of calls, where '<i>-s</i>' and '<i>-n Node</i>' are constant, only the first call starts the Erlang node. This makes the rest of the communication very fast. This flag is currently only available on Unix-like platforms (Linux, Mac OS X, Solaris, and so on).</p> <p>-sname Node</p>
<p>(One of <i>-n</i>, <i>-name</i>, <i>-sname</i> or <i>-address</i> is required.) <i>Node</i> is the name of the peer node to be started or communicated with. It is assumed that <i>Node</i> is started with <i>erl -sname</i>, which means that short node names are used. If option <i>-s</i> is specified, an Erlang node is started (if necessary) with <i>erl -sname</i>.</p> <p>-timeout Seconds</p>
<p>( <i>Optional.</i>) Aborts the <i>erl_call</i> process after the timeout expires. Note that this does not abort commands that have already been started with <i>-a</i>, <i>-e</i>, or similar.</p> <p>-v</p>
<p>( <i>Optional.</i>) Prints a lot of <i>verbose</i> information. This is only useful for the developer and maintainer of <i>erl_call</i>.</p> <p>-x ErlScript</p>
<p>( <i>Optional.</i>) Specifies another name of the Erlang startup script to be used. If not specified, the standard <i>erl</i> startup script is used.</p>  <h3>Examples</h3>
<p>To start an Erlang node and call <i>erlang:time/0</i>:</p>

<dl> 
 
<dd> <pre>erl_call -s -a 'erlang time' -n madonna
{18,27,34}
    </pre>  </dd>
</dl>
<p>To terminate an Erlang node by calling <i>erlang:halt/0</i>:</p>

<dl> 
 
<dd> <pre>erl_call -s -a 'erlang halt' -n madonna
    </pre>  </dd>
</dl>
<p>To apply with many arguments:</p>

<dl> 
 
<dd> <pre>erl_call -s -a 'lists seq [1,10]' -n madonna
    </pre>  </dd>
</dl>
<p>To evaluate some expressions (<i>the input ends with EOF (Control-D)</i>):</p>

<dl> 
 
<dd> <pre>erl_call -s -e -n madonna
statistics(runtime),
X=1,
Y=2,
{_,T}=statistics(runtime),
{X+Y,T}.
^D
{ok,{3,0}}
    </pre>  </dd>
</dl>
<p>To compile a module and run it (<i>again, the input ends with EOF (Control-D)</i>):</p>

<p>(In the example, the output has been formatted afterwards.)</p>

<dl> 
 
<dd> <pre>erl_call -s -m -a procnames -n madonna
-module(procnames).
-compile(export_all).
start() -&gt;
        P = processes(),
        F = fun(X) -&gt; {X,process_info(X,registered_name)} end,
        lists:map(F,[],P).
^D
[{&lt;madonna@chivas.du.etx.ericsson.se,0,0&gt;,
                  {registered_name,init}},
 {&lt;madonna@chivas.du.etx.ericsson.se,2,0&gt;,
                  {registered_name,erl_prim_loader}},
 {&lt;madonna@chivas.du.etx.ericsson.se,4,0&gt;,
                  {registered_name,error_logger}},
 {&lt;madonna@chivas.du.etx.ericsson.se,5,0&gt;,
                  {registered_name,application_controller}},
 {&lt;madonna@chivas.du.etx.ericsson.se,6,0&gt;,
                  {registered_name,kernel}},
 {&lt;madonna@chivas.du.etx.ericsson.se,7,0&gt;,
                  []},
 {&lt;madonna@chivas.du.etx.ericsson.se,8,0&gt;,
                  {registered_name,kernel_sup}},
 {&lt;madonna@chivas.du.etx.ericsson.se,9,0&gt;,
                  {registered_name,net_sup}},
 {&lt;madonna@chivas.du.etx.ericsson.se,10,0&gt;,
                  {registered_name,net_kernel}},
 {&lt;madonna@chivas.du.etx.ericsson.se,11,0&gt;,
                  []},
 {&lt;madonna@chivas.du.etx.ericsson.se,12,0&gt;,
                  {registered_name,global_name_server}},
 {&lt;madonna@chivas.du.etx.ericsson.se,13,0&gt;,
                  {registered_name,auth}},
 {&lt;madonna@chivas.du.etx.ericsson.se,14,0&gt;,
                  {registered_name,rex}},
 {&lt;madonna@chivas.du.etx.ericsson.se,15,0&gt;,
                  []},
 {&lt;madonna@chivas.du.etx.ericsson.se,16,0&gt;,
                  {registered_name,file_server}},
 {&lt;madonna@chivas.du.etx.ericsson.se,17,0&gt;,
                  {registered_name,code_server}},
 {&lt;madonna@chivas.du.etx.ericsson.se,20,0&gt;,
                  {registered_name,user}},
 {&lt;madonna@chivas.du.etx.ericsson.se,38,0&gt;,
                  []}]
    </pre>  </dd>
</dl>
<p>To forward standard output without printing the result term (<i>again, the input ends with EOF (Control-D)</i>):</p>

<dl> 
 
<dd> <pre>erl_call -s -e -sname madonna -fetch_stdout -no_result_term
io:format(&quot;Number of schedulers: ~p~n&quot;, [erlang:system_info(schedulers)]),
io:format(&quot;Number of logical cores: ~p~n&quot;, [erlang:system_info(logical_processors_available)]).
^D
Number of schedulers: 8
Number of logical cores: 8
    </pre>  </dd>
</dl>
