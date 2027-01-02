---
title: "just-mrrc(5)"
name: "just-mrrc"
section: "5"
letter: "j"
url: "/docs/linux/man/5-just-mrrc/"
description: "just-mrrc – The format of the configuration used by just-mr(1)"
---

<p>just-mrrc – The format of the configuration used by <b></b><b>just-mr</b><b></b>(1)</p> <h2>DESCRIPTION</h2>
<p>The file is read as JSON. Any other serialization describing the same JSON object is equivalent. We assume, that in JSON objects, each key occurs at most once; it is implementation defined how repetitions of the same key are treated.</p> <h3>Location objects</h3>
<p>A <i>location</i> is a JSON object with the keys <i></i><i>&quot;root&quot;</i><i></i>, <i></i><i>&quot;path&quot;</i><i></i>, and <i></i><i>&quot;base&quot;</i><i></i>.</p>
<p>The value for key <i></i><i>&quot;root&quot;</i><i></i> is either <i></i><i>&quot;workspace&quot;</i><i></i>, <i></i><i>&quot;home&quot;</i><i></i>, or <i></i><i>&quot;system&quot;</i><i></i>, which have the following meanings:</p>
<ul> <li><i></i><i>&quot;workspace&quot;</i><i></i> refers to the root of the workspace in which the just-mr invocation was issued (not the workspace of the requested main repository). This location root is ignored if <b></b><b>just-mr</b><b></b> was not invoked from inside a workspace.</li> <li><i></i><i>&quot;home&quot;</i><i></i> refers to the user’s home directory.</li> <li><i></i><i>&quot;system&quot;</i><i></i> refers to the system root <i></i><i>/</i><i></i>.</li>
</ul>
<p>The value for key <i></i><i>&quot;path&quot;</i><i></i> is the relative path of the item to locate within the location root.</p>
<p>The value for key <i></i><i>&quot;base&quot;</i><i></i> is a relative path within the location root. This path is only relevant for locations of config files. If such a config file contains relative paths, those will be resolved relative to the specified base. If omitted, the default value <i></i><i>&quot;.&quot;</i><i></i> is used.</p> <h3>The just-mrrc format</h3>
<p>The just-mrrc is given by a JSON object.</p>
<ul> <li>The value for the key <i></i><i>&quot;config lookup order&quot;</i><i></i> is a JSON list of location objects, specifying where to look for multi-repository configurations (see <b></b><b>just-mr-repository-config</b><b></b>(5) for more detail). The lookup is performed in the same order the location objects appear in the list.</li> <li>The value for the key <i></i><i>&quot;absent&quot;</i><i></i>, if provided, is a JSON list of location objects to search for a file specifying the list of absent repositories.</li> <li>The value for the key <i></i><i>&quot;local build root&quot;</i><i></i> is a single location object, specifying the path to use as the local build root. For more details, see <b></b><b>just-mr</b><b></b>(1).</li> <li>The value for the key <i></i><i>&quot;checkout locations&quot;</i><i></i> is a single location object, specifying the path to the file describing checkout locations and additional mirror locations. For more details, see <b></b><b>just-mr</b><b></b>(1).</li> <li>The value for the key <i></i><i>&quot;distdirs&quot;</i><i></i> is a JSON list of location objects, specifying where to look for distribution files (usually collected via the subcommand <b></b><b>fetch</b><b></b>). The lookup is performed in the same order the location objects appear in the list. For more details, see <b></b><b>just-mr</b><b></b>(1).</li> <li>The value for the key <i></i><i>&quot;just&quot;</i><i></i> is a single location object, specifying the path to the <b></b><b>justbuild</b><b></b> binary to use for execution, if <b></b><b>just-mr</b><b></b> is used as a launcher.</li> <li>The value for the key <i></i><i>&quot;git&quot;</i><i></i> is a single location object, specifying the path to the git binary to use in the instances when <b></b><b>just-mr</b><b></b> needs to shell out.</li> <li>The value for the key <i></i><i>&quot;local launcher&quot;</i><i></i>, if given, is list of strings setting the default for local launcher for <b></b><b>just-mr</b><b></b>; command-line arguments take precedence over the value in the configuration file. If the key <i></i><i>&quot;local launcher&quot;</i><i></i> is absent, the default <i></i><i>[&quot;env&quot;, &quot;--&quot;]</i><i></i> is assumed.</li> <li>The value for the key <i></i><i>&quot;log limit&quot;</i><i></i>, if given, sets the default value for the log limit, that can be overridden by the command-line options.</li> <li>The value for the key <i></i><i>&quot;restrict stderr log limit&quot;</i><i></i>, if given, sets the default value for the restriction of the log limit on console; this value can be overridden by the command-line option.</li> <li>The value <i></i><i>&quot;log files&quot;</i><i></i>, if given, has to be a list of location objects, specifying additional log files, on top of those specified on the command line.</li> <li>The value for the key <i></i><i>&quot;remote execution&quot;</i><i></i> is a JSON object specifying the remote execution options for <b></b><b>just-mr</b><b></b>.</li>
</ul>
<p>For subkey <i></i><i>&quot;address&quot;</i><i></i> the value is a string specifying the remote execution address in a NAME:PORT format.</p>
<p>For subkey <i></i><i>&quot;instance name</i><i></i> the value is a string specifying the remote execution instance name to be used.</p>
<p>For subkey <i></i><i>&quot;compatible&quot;</i><i></i> the value is a flag which specifies whether the remote endpoint uses the original remote execution protocol.</p>
<p>Each subkey value can be overwritten by its corresponding command-line argument.</p>
<dl> 
<dt>•</dt> 
<dd>The value for the key <i></i><i>&quot;remote serve&quot;</i><i></i> is a JSON object specifying the remote serve options for <b></b><b>just-mr</b><b></b>.</dd>
</dl>
<p>For subkey <i></i><i>&quot;address&quot;</i><i></i> the value is a string specifying the remote serve address in a NAME:PORT format.</p>
<p>Each subkey value can be overwritten by its corresponding command-line argument.</p>
<dl> 
<dt>•</dt> 
<dd>The value for the key <i></i><i>&quot;authentication&quot;</i><i></i> is a JSON object specifying client-side authentication options for <b></b><b>just-mr</b><b></b>.</dd>
</dl>
<p>For subkey <i></i><i>&quot;ca cert&quot;</i><i></i> the value is a single location object specifying the path to a TLS CA certificate. For subkey <i></i><i>&quot;client cert&quot;</i><i></i> the value is a single location object specifying the path to a TLS client certificate.</p>
<p>For subkey <i></i><i>&quot;client key&quot;</i><i></i> the value is a single location object specifying the path to a TLS client key.</p>
<p>Each subkey value can be overwritten by its corresponding command-line argument.</p>
<ul> <li>The value for the key <i></i><i>&quot;remote-execution properties&quot;</i><i></i>, if provided, has to be a list of strings. Each entry is forwarded as --remote-execution-property to the invocation of the build tool, if <b></b><b>just-mr</b><b></b> is used as a launcher.</li> <li>The value for the key <i></i><i>&quot;max attempts&quot;</i><i></i>, if provided, has to be a number. If a remote procedure call (rpc) returns grpc::StatusCode::UNAVAILABLE, that rpc is retried at most this number of times.</li> <li>The value for the key <i></i><i>&quot;initial backoff seconds&quot;</i><i></i>, if provided, has to be a number. Before retrying an rpc the second time, the client will wait the given amount of seconds plus a jitter, to better distribute the workload.</li> <li>The value for the key <i></i><i>&quot;max backoff seconds&quot;</i><i></i>, if provided, has to be a number. Normally, on subsequent retries, the backoff time is doubled; this number specifies the maximal time between attempts of an rpc, not counting the jitter.</li> <li>The value for the key <i></i><i>&quot;just files&quot;</i><i></i> is a JSON object. The keys correspond to options that some <b></b><b>justbuild</b><b></b> subcommands accept and require a file as argument. For each key, the value is a list of location objects. When <b></b><b>just-mr</b><b></b> is used as a launcher and the invoked subcommand is known to support this option, this option is set in the <b></b><b>justbuild</b><b></b> invocation with the first matching entry, if any. The supported options are <i></i><i>&quot;config&quot;</i><i></i> and <i></i><i>endpoint-configuration</i><i></i>.</li> <li>The value for the key <i></i><i>&quot;just args&quot;</i><i></i> is a JSON object. Its keys are <b></b><b>justbuild</b><b></b> subcommands and its value is a JSON list of strings. For the corresponding subcommand, these strings are prefixed to the <b></b><b>justbuild</b><b></b> argument vector (after all other options provided through the rc file), if <b></b><b>just-mr</b><b></b> is used as a launcher.</li> <li>The value for the key <i></i><i>&quot;rc files&quot;</i><i></i>, if given, is a list of location objects. For those location objects that refer to an existing file, this file is read as an additional rc file overlaying the given rc file in the specified order; the value of &quot;rc files&quot; in the overlaying files is ignored.</li>
</ul>
<p>In this way, an rc file committed to a repository can be allowed to set a sensible configuration, remote-execution and serve end points, etc. This is particularly useful when simultaneously working on several projects with different settings.</p>
<dl> 
<dt>•</dt> 
<dd>The value for the key <i></i><i>&quot;invocation log&quot;</i><i></i> is a JSON object specifying how each invocation should be logged. It supports the following subkeys.</dd>
</dl> <ul> <li><i></i><i>&quot;directory&quot;</i><i></i> A simple location object specifying under which directory the invocations should be logged. If not given, no invocation logging will happen.</li> <li><i></i><i>&quot;project id&quot;</i><i></i> A path fragment specifying the subdirectory of the given directory; if not specified, &quot;unknown&quot; will be used. Under this directory, for each invocation, an invocation-log directory will be created. The <i></i><i>&quot;project id&quot;</i><i></i> is given as a separate subkey, in order to allow workspace-specific rc files that are merged in to set this value.</li> <li><i></i><i>&quot;invocation message&quot;</i><i></i> An additional info message to be shown, followed by the base name of the invocation logging directory.</li> <li><i></i><i>&quot;metadata&quot;</i><i></i> A file name specifying where in the invocation-log directory the metadata file should be stored. If not given, no metadata file will be written. See <b></b><b>just-profile</b><b></b>(5) for details of the format.</li> <li><i></i><i>&quot;context variables&quot;</i><i></i> An optional list of environment variables, which are captured at invocation time and stored as key-value pairs in the metadata file. These variables do not affect the build in any way. Instead, they are supposed to provide useful context information about the invocation like username, merge-request ID or source branch.</li> <li><i></i><i>&quot;--dump-graph&quot;</i><i></i> A file name specifying the file in the invocation-log directory for an invocation-specific --dump-graph option.</li> <li><i></i><i>&quot;--dump-plain-graph&quot;</i><i></i> A file name specifying the file in the invocation-log directory for an invocation-specific --dump-plain-graph option.</li> <li><i></i><i>&quot;--dump-artifacts-to-build&quot;</i><i></i> A file name specifying the file in the invocation-log directory for the invocation-specific --dump-artifacts-to-build option.</li> <li><i></i><i>&quot;--dump-artifacts&quot;</i><i></i> A file name specifying in the file in the invocation-log directory for the invocation-specific --dump-artifacts option.</li> <li><i></i><i>&quot;--profile&quot;</i><i></i> A file name specifying the file in invocation-log directory for an invocation-specific --profile option.</li>
</ul> <h2>EXAMPLE</h2>
<p>An example just-mrrc file could look like the following:</p>
<dl> 
 
<dd> <pre>{ &quot;rc files&quot;:
  [ {&quot;root&quot;: &quot;workspace&quot;, &quot;path&quot;: &quot;rc.json&quot;}
  , {&quot;root&quot;: &quot;workspace&quot;, &quot;path&quot;: &quot;etc/rc.json&quot;}
  ]
, &quot;config lookup order&quot;:
  [ {&quot;root&quot;: &quot;workspace&quot;, &quot;path&quot;: &quot;repos.json&quot;}
  , {&quot;root&quot;: &quot;workspace&quot;, &quot;path&quot;: &quot;etc/repos.json&quot;}
  , {&quot;root&quot;: &quot;home&quot;, &quot;path&quot;: &quot;.just-repos.json&quot;}
  , {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;etc/just-repos.json&quot;}
  ]
, &quot;invocation log&quot;:
  { &quot;directory&quot;: {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;var/opt/just-invocation&quot;}
  , &quot;metadata&quot;: &quot;metadata.json&quot;
  , &quot;--dump-graph&quot;: &quot;graph.json&quot;
  , &quot;--profile&quot;: &quot;profile.json&quot;
  }
, &quot;absent&quot;:
  [ {&quot;root&quot;: &quot;workspace&quot;, &quot;path&quot;: &quot;etc/absent.json&quot;}
  , {&quot;root&quot;: &quot;home&quot;, &quot;path&quot;: &quot;.just-absent&quot;}
  ]
, &quot;local build root&quot;: {&quot;root&quot;: &quot;home&quot;, &quot;path&quot;: &quot;.cache/just&quot;}
, &quot;checkout locations&quot;: {&quot;root&quot;: &quot;home&quot;, &quot;path&quot;: &quot;.just-local.json&quot;}
, &quot;local launcher&quot;: [&quot;env&quot;, &quot;--&quot;]
, &quot;log limit&quot;: 5
, &quot;restrict stderr log limit&quot;: 4
, &quot;log files&quot;: [{&quot;root&quot;: &quot;home&quot;, &quot;path&quot;: &quot;.log/just/latest-invocation&quot;}]
, &quot;distdirs&quot;: [{&quot;root&quot;: &quot;home&quot;, &quot;path&quot;: &quot;.distfiles&quot;}]
, &quot;just&quot;: {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;usr/bin/justbuild&quot;}
, &quot;git&quot;: {&quot;root&quot;: &quot;system&quot;, &quot;path&quot;: &quot;usr/bin/git&quot;}
, &quot;remote execution&quot;: {&quot;address&quot;: &quot;10.0.0.1:8980&quot;}
, &quot;remote-execution properties&quot;: [&quot;image:development-v1.2.3&quot;]
, &quot;just args&quot;:
  { &quot;build&quot;: [&quot;-J&quot;, &quot;64&quot;]
  , &quot;install&quot;: [&quot;-J&quot;, &quot;64&quot;, &quot;--remember&quot;]
  , &quot;install-cas&quot;: [&quot;--remember&quot;]
  }
, &quot;just files&quot;:
  { &quot;config&quot;:
    [ {&quot;root&quot;: &quot;workspace&quot;, &quot;path&quot;: &quot;etc/config.json&quot;}
    , {&quot;root&quot;: &quot;home&quot;, &quot;path&quot;: &quot;.just-config&quot;}
    ]
  }
}
    </pre> </dd>
</dl> <h2>See also</h2>
<p><b></b><b>just-mr</b><b></b>(1), <b></b><b>just-mr-repository-config</b><b></b>(5)</p>
