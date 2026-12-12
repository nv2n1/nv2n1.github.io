---

title: "prelude-manager(1)"
name: "prelude-manager"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prelude-manager/"
description: "prelude-manager – Collects and normalize events."
---

<p> prelude-manager &#8211; Collects and normalize events.</p>
<h2>SYNOPSIS</h2>
<p> <code>prelude-manager [options]</code></p>
<h2>DESCRIPTION</h2>
<p> Prelude Manager is a high-availability server which can collect, filter, relay, reverse-relay, normalize and store events. Events can come from registered analyzers and/or managers. The common usage is to store nomalized events into a database, thus this can be extended to store informations in plain text or xml files. </p>
<h2>OPTIONS</h2>
<p> Some prelude-manager option are contextual, they have to be prefixed by another. </p>
<p> <code>--prelude</code> Prelude generic options </p>
<p> <code>--profile=&lt;name&gt;</code> Profile to use for this analyzer </p>
<p> <code>--heartbeat-interval=&lt;interval&gt;</code> Number of seconds between two heartbeat </p>
<p> <code>--server-addr=&lt;address&gt;</code> Address where this sensor should report to (addr:port) </p>
<p> <code>--analyzer-name=&lt;name&gt;</code> Name for this analyzer </p>
<dl>
<dt><code>--db=&lt;INAME&gt;</code></dt>
<dd> Options for the libpreludedb plugin </dd>
<p> <code>-t, --type=&lt;type&gt;</code> Type of database (mysql/pgsql/sqlite3) </p>
<p> <code>-l, --log=&lt;file name&gt;</code> Log all queries in a file, should be only used for debugging purpose </p>
<p> <code>-h, --host=&lt;address&gt;</code> The host where the database server is running (in case of client/server database) </p>
<p> <code>-f, --file=&lt;file name&gt;</code> The file where the database is stored (in case of file based database) </p>
<p> <code>-p, --port=&lt;port number&gt;</code> The port where the database server is listening (in case of client/server database) </p>
<p> <code>-d, --name=&lt;name&gt;</code> The name of the database where the alerts will be stored </p>
<p> <code>-u, --user=&lt;user&gt;</code> User of the database (in case of client/server database) </p>
<p> <code>-P, --pass=&lt;password&gt;</code> Password for the user (in case of client/server database)</p>
<dd>
<p> <code>--debug=&lt;INAME&gt;</code> Option for the debug plugin </p>
<p> <code>-o, --object=&lt;name&gt;</code> Name of IDMEF object to print (no object provided will print the entire message) </p>
<p> <code>-l, --logfile=&lt;file name&gt;</code> Specify output file to use (default to stdout)</p>
</dd><dd>
<p> <code>--relaying=&lt;INAME&gt;</code> Relaying plugin option </p>
<p> <code>-p, --parent-managers=&lt;address&gt;</code> List of managers address:port pair where messages should be sent to</p>
</dd><dd>
<p> <code>--textmod=&lt;INAME&gt;</code> Option for the textmod plugin </p>
<p> <code>-l, --logfile=&lt;file name&gt;</code> Specify logfile to use</p>
</dd><dd>
<p> <code>--xmlmod=&lt;INAME&gt;</code> Option for the xmlmod plugin </p>
<p> <code>-l, --logfile=&lt;file name&gt;</code> Specify output file to use </p>
<p> <code>-v, --validate=&lt;xml&gt;</code> Validate IDMEF XML output against DTD </p>
<p> <code>-f, --format=&lt;format&gt;</code> Format XML output so that it is readable </p>
<p> <code>-d, --disable-buffering=&lt;boolean&gt;</code> Disable output file buffering to prevent truncated tags </p>
<p> <code>--idmef-criteria-filter=&lt;INAME&gt;</code> Filter message based on IDMEF criteria </p>
<p> <code>-r, --rule=&lt;rule&gt;</code> Filter rule, or filename containing rule </p>
<p> <code>--hook=&lt;value&gt;</code> Where the filter should be hooked (reporting|reverse-relaying|plugin name)</p>
</dd><dd>
<p> <code>--config=&lt;file name&gt;</code> Configuration file to use</p>
</dd><dt><code>-v, --version</code></dt>
<dd> Print version number</dd>
<dt><code>-D, --debug-level=&lt;level&gt;</code></dt>
<dd> Run in debug mode</dd>
<dt><code>-d, --daemon</code></dt>
<dd> Run in daemon mode</dd>
<dt><code>-P, --pidfile=&lt;file name&gt;</code></dt>
<dd> Write Prelude PID to pidfile</dd>
<dt><code>-c, --child-managers=&lt;address&gt;</code></dt>
<dd> List of managers address:port pair where messages should be gathered from</dd>
<dt><code>-l, --listen=&lt;address&gt;</code></dt>
<dd> Address the sensors server should listen on (addr:port)</dd>
<dt><code>-f, --failover=&lt;boolean&gt;</code></dt>
<dd> Enable failover for specified report plugin</dd>
<dt><code>-h, --help</code></dt>
<dd> Print help </dd>
</dl>
<h2>FILES</h2>
<p> <code>/etc/prelude/prelude-manager.conf </code> &#8211; the configuration file </p>
<h2>BUGS</h2>
<p> This man page hadn&#8217;t been proof-read yet. </p>
<h2>SEE ALSO</h2>
<p> prelude-adduser(1) </p>
