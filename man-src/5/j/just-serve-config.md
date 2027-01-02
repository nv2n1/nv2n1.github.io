---
title: "just-serve-config(5)"
name: "just-serve-config"
section: "5"
letter: "j"
url: "/docs/linux/man/5-just-serve-config/"
description: "just-serve-config – The format of the configuration used by the serve subcommand of justbuild(1)"
---

<p>just-serve-config – The format of the configuration used by the <b></b><b>serve</b><b></b> subcommand of <b></b><b>justbuild</b><b></b>(1)</p> <h2>DESCRIPTION</h2>
<p>The file is read as JSON. Any other serialization describing the same JSON object is equivalent. We assume, that in JSON objects, each key occurs at most once; it is implementation defined how repetitions of the same key are treated.</p> <h3>Location objects</h3>
<p>The general syntax and semantics of a location object are described in <b></b><b>just-mrrc</b><b></b>(5). Here we use a restricted form where the value for key <i></i><i>&quot;root&quot;</i><i></i> can only be either <i></i><i>&quot;home&quot;</i><i></i> or <i></i><i>&quot;system&quot;</i><i></i>. This is because just serve is not aware of the concept of workspaces.</p> <h3>The just-serve configuration format</h3>
<p>The configuration file is given by a JSON object.</p>
<ul> <li>The value for the key <i></i><i>&quot;local build root&quot;</i><i></i> is a single location object, specifying the path to use as the root for local CAS, cache, and build directories. The path will be created if it does not exist already.</li> <li>The value for the key <i></i><i>&quot;repositories&quot;</i><i></i> is a list of location objects, specifying paths to Git repositories for <b></b><b>justbuild</b><b></b> <b></b><b>serve</b><b></b> to use as additional object lookup locations. The paths are to be used in the order given and only if requested objects are not found in the local build root.</li> <li>The value for the key <i></i><i>&quot;logging&quot;</i><i></i> is a JSON object specifying logging options.</li>
</ul>
<p>For subkey <i></i><i>&quot;files&quot;</i><i></i> the value is a list of location objects, specifying one or more local log files to use.</p>
<p>For subkey <i></i><i>&quot;limit&quot;</i><i></i> the value is an integer setting the default for the log limit.</p>
<p>For subkey <i></i><i>&quot;restrict stderr limit&quot;</i><i></i> the value is an integer setting a restriction for the log on stderr.</p>
<p>For subkey <i></i><i>&quot;plain&quot;</i><i></i> the value is a flag. If set, do not use ANSI escape sequences to highlight messages.</p>
<p>For subkey <i></i><i>&quot;append&quot;</i><i></i> the value is a flag. If set, append messages to log file instead of overwriting existing.</p>
<dl> 
<dt>•</dt> 
<dd>The value for the key <i></i><i>&quot;authentication&quot;</i><i></i> is a JSON object specifying client-side authentication options for <b></b><b>justbuild</b><b></b> <b></b><b>serve</b><b></b> when communicating with the remote execution endpoint.</dd>
</dl>
<p>For subkey <i></i><i>&quot;ca cert&quot;</i><i></i> the value is a single location object, specifying the path to a TLS CA certificate.</p>
<p>For subkey <i></i><i>&quot;client cert&quot;</i><i></i> the value is a single location object, specifying the path to a TLS client certificate.</p>
<p>For subkey <i></i><i>&quot;client key&quot;</i><i></i> the value is a single location object, specifying the path to a TLS client key.</p>
<dl> 
<dt>•</dt> 
<dd>The value for the key <i></i><i>&quot;remote service&quot;</i><i></i> is a JSON object specifying the server arguments for running <b></b><b>justbuild</b><b></b> <b></b><b>serve</b><b></b> as a service.</dd>
</dl>
<p>For subkey <i></i><i>&quot;interface&quot;</i><i></i> the value specifies the interface of the service. If unset, the loopback device is used.</p>
<p>For subkey <i></i><i>&quot;port&quot;</i><i></i> the value specifies the port to which the service is to listen. If unset, the service will choose to the first available one.</p>
<p>For subkey <i></i><i>&quot;pid file&quot;</i><i></i> the value is a single location object, specifying the path to a file to which the pid should be stored in plain text. If the file exists, it will be overwritten.</p>
<p>For subkey <i></i><i>&quot;info file&quot;</i><i></i> the value specifies a single location object, specifying the path to a file file to which the used port, interface, and pid should be stored in JSON format. If the file exists, it will be overwritten.</p>
<p>For subkey <i></i><i>&quot;server cert&quot;</i><i></i> the value is a single location object, specifying the path to a TLS server certificate.</p>
<p>For subkey <i></i><i>&quot;server key&quot;</i><i></i> the value is a single location object, specifying the path to a TLS server key.</p>
<dl> 
<dt>•</dt> 
<dd>The value for the key <i></i><i>&quot;execution endpoint&quot;</i><i></i> is a JSON object specifying the arguments of a remote execution endpoint to be used by <b></b><b>justbuild</b><b></b> <b></b><b>serve</b><b></b>.</dd>
</dl>
<p>For subkey <i></i><i>&quot;address&quot;</i><i></i> the value is a string specifying the remote execution address in a NAME:PORT format.</p>
<p>For subkey <i></i><i>&quot;instance name</i><i></i> the value is a string specifying the remote execution instance name to be used.</p>
<p>For subkey <i></i><i>&quot;client address&quot;</i><i></i> the value is a string specifying the remote execution address used by the client in a NAME:PORT format. If not provided, it defaults to <i></i><i>&quot;address&quot;</i><i></i>.</p>
<p>For subkey <i></i><i>&quot;compatible&quot;</i><i></i> the value is a flag which specifies whether the remote endpoint uses the original remote execution protocol.</p>
<p>If the key <i></i><i>&quot;execution endpoint&quot;</i><i></i> is given, the following three keys will be evaluated as well:</p> <dl> 
<dt>•</dt> 
<dd><i></i><i>&quot;max-attempts&quot;</i><i></i>: the value must be a number specifying the maximum number of attempts to perform when a remote procedure call (to the <i></i><i>&quot;execution endpoint&quot;</i><i></i> given) fails because the resource is unavailable.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><i></i><i>&quot;initial-backoff-seconds&quot;</i><i></i>: the value must be a number; before retrying the second time, the client will wait the given amount of seconds plus a jitter, to better distribute the workload.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><i></i><i>&quot;max-backoff-seconds&quot;</i><i></i>: the value must be a number; from the third attempt (included) on, the backoff time is doubled at each attempt, until it exceeds the &quot;max-backoff-seconds&quot; value. From that point, the waiting time is computed as &quot;max-backoff-seconds&quot; value plus a jitter.</dd>
</dl> <ul> <li>The value for the key <i></i><i>&quot;jobs&quot;</i><i></i> specifies the number of jobs to run. If unset, the number of available cores is used.</li> <li>The value for the key <i></i><i>&quot;build&quot;</i><i></i> is a JSON object specifying arguments used by <b></b><b>justbuild</b><b></b> <b></b><b>serve</b><b></b> to orchestrate remote builds.</li>
</ul>
<p>For subkey <i></i><i>&quot;build jobs&quot;</i><i></i> the value specifies the number of jobs to run during a remote build. If unset, the same value as for outer key <i></i><i>&quot;jobs&quot;</i><i></i> is used.</p>
<p>For subkey <i></i><i>&quot;action timeout&quot;</i><i></i> the value in a number specifying the timeout limit in seconds for actions run during a remote build. If unset, the default value 300 is used.</p>
<p>For subkey <i></i><i>&quot;target-cache write strategy&quot;</i><i></i> the value has to be one of the values <i></i><i>&quot;disable&quot;</i><i></i>, <i></i><i>&quot;sync&quot;</i><i></i>, or <i></i><i>&quot;split&quot;</i><i></i>. The default is <i></i><i>&quot;sync&quot;</i><i></i>, giving the instruction to synchronize artifacts and write target-level cache entries. The value <i></i><i>&quot;split&quot;</i><i></i> does the same using blob splitting when synchronizing artifacts, provided it is supported by the remote-execution endpoint. The value <i></i><i>&quot;disable&quot;</i><i></i> disables adding new entries to the target-level cache, which defeats the purpose of typical set up to share target-level computations between clients.</p>
<p>For the subkey <i></i><i>&quot;local launcher&quot;</i><i></i>, if given, the value has to be a list. This list is used as local launcher for the build in the case the serve process acts simultaneously as remote-execution endpoint. If unset (or null), the value [&quot;env&quot;, &quot;--&quot;] will be taken as default.</p> <h2>EXAMPLE</h2>
<p>An example serve configuration file could look as follows.</p>
<dl> 
 
<dd> <pre>{ &quot;local build root&quot;: {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;var/just-serve/root&quot;}
, &quot;authentication&quot;:
  { &quot;ca cert&quot;:
    {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;etc/just-serve/certs/ca.crt&quot;}
  , &quot;client cert&quot;:
    {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;etc/just-serve/certs/client.crt&quot;}
  , &quot;client key&quot;:
    {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;etc/just-serve/certs/client.key&quot;}
  }
, &quot;remote service&quot;:
  { &quot;interface&quot;: &quot;192.0.2.1&quot;
  , &quot;port&quot;: 9999
  , &quot;pid file&quot;:
    {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;var/run/just-serve/server.pid&quot;}
  , &quot;server cert&quot;:
    {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;etc/just-serve/certs/server.crt&quot;}
  , &quot;server key&quot;:
    {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;etc/just-serve/certs/server.key&quot;}
  }
, &quot;execution endpoint&quot;: {&quot;address&quot;: &quot;198.51.100.1:8989&quot;}
, &quot;repositories&quot;:
  [ {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;var/just-serve/repos/third-party-distfiles&quot;}
  , {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;var/just-serve/repos/project-foo&quot;}
  , {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;var/just-serve/repos/project-bar&quot;}
  ]
, &quot;logging&quot;:
  {&quot;files&quot;: [{&quot;root&quot;: &quot;home&quot;, &quot;path&quot;: &quot;.log/just-serve/latest&quot;}]}
, &quot;jobs&quot;: 8
, &quot;build&quot;: {&quot;build jobs&quot;: 128}
, &quot;max-attempts&quot;: 10
, &quot;initial-backoff-seconds&quot;: 10
, &quot;max-backoff-seconds&quot;: 60
}
    </pre> </dd>
</dl> <h2>See also</h2>
<p><b></b><b>justbuild</b><b></b>(1), <b></b><b>just-mrrc</b><b></b>(5)</p>
