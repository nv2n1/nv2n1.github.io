---
title: "pg_recvlogical(1)"
name: "pg_recvlogical"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_recvlogical/"
description: "pg_recvlogical – control PostgreSQL logical decoding streams"
---

<p>pg_recvlogical – control PostgreSQL logical decoding streams</p> <h2>SYNOPSIS</h2>
<pre><code>pg_recvlogical [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pg_recvlogical</b> controls logical decoding replication slots and streams data from such replication slots.</p>
<p>It creates a replication-mode connection, so it is subject to the same constraints as <b>pg_receivewal</b>(1), plus those for logical replication (see Chapter 47).</p>
<p><b>pg_recvlogical</b> has no equivalent to the logical decoding SQL interface's peek and get modes. It sends replay confirmations for data lazily as it receives it and on clean exit. To examine pending data on a slot without consuming it, use <b>pg_logical_slot_peek_changes</b>.</p>
<p>In the absence of fatal errors, pg_recvlogical will run until terminated by the SIGINT (Control+C) or SIGTERM signal.</p>
<p>When pg_recvlogical receives a SIGHUP signal, it closes the current output file and opens a new one using the filename specified by the <b>--file</b> option. This allows us to rotate the output file by first renaming the current file and then sending a SIGHUP signal to pg_recvlogical.</p> <h2>OPTIONS</h2>
<p>At least one of the following options must be specified to select an action:</p>
<p><b>--create-slot</b></p>
<p>Create a new logical replication slot with the name specified by <b>--slot</b>, using the output plugin specified by <b>--plugin</b>, for the database specified by <b>--dbname</b>.</p><p>The <b>--slot</b> and <b>--dbname</b> are required for this action.</p>
<p>The <b>--enable-two-phase</b> and <b>--enable-failover</b> options can be specified with <b>--create-slot</b>.</p> <p><b>--drop-slot</b></p>
<p>Drop the replication slot with the name specified by <b>--slot</b>, then exit.</p><p>The <b>--slot</b> is required for this action.</p> <p><b>--start</b></p>
<p>Begin streaming changes from the logical replication slot specified by <b>--slot</b>, continuing until terminated by a signal. If the server side change stream ends with a server shutdown or disconnect, retry in a loop unless <b>--no-loop</b> is specified.</p><p>The <b>--slot</b> and <b>--dbname</b>, <b>--file</b> are required for this action.</p>
<p>The stream format is determined by the output plugin specified when the slot was created.</p>
<p>The connection must be to the same database used to create the slot.</p> <p><b>--create-slot</b> and <b>--start</b> can be specified together. <b>--drop-slot</b> cannot be combined with another action.</p>
<p>The following command-line options control the location and format of the output and other replication behavior:</p>
<p><b>-E </b><b></b><i>lsn</i> <br/> <b>--endpos=</b><b></b><i>lsn</i></p>
<p>In <b>--start</b> mode, automatically stop replication and exit with normal exit status 0 when receiving reaches the specified LSN. If specified when not in <b>--start</b> mode, an error is raised.</p><p>If there's a record with LSN exactly equal to <i>lsn</i>, the record will be output.</p>
<p>The <b>--endpos</b> option is not aware of transaction boundaries and may truncate output partway through a transaction. Any partially output transaction will not be consumed and will be replayed again when the slot is next read from. Individual messages are never truncated.</p> <p><b>--enable-failover</b></p>
<p>Enables the slot to be synchronized to the standbys. This option may only be specified with <b>--create-slot</b>.</p>
<p><b>-f </b><b></b><i>filename</i> <br/> <b>--file=</b><b></b><i>filename</i></p>
<p>Write received and decoded transaction data into this file. Use - for stdout.</p><p>This parameter is required for <b>--start</b>.</p> <p><b>-F </b><b></b><i>interval_seconds</i> <br/> <b>--fsync-interval=</b><b></b><i>interval_seconds</i></p>
<p>Specifies how often pg_recvlogical should issue <b>fsync()</b> calls to ensure the output file is safely flushed to disk.</p><p>The server will occasionally request the client to perform a flush and report the flush position to the server. This setting is in addition to that, to perform flushes more frequently.</p>
<p>Specifying an interval of 0 disables issuing <b>fsync()</b> calls altogether, while still reporting progress to the server. In this case, data could be lost in the event of a crash.</p> <p><b>-I </b><b></b><i>lsn</i> <br/> <b>--startpos=</b><b></b><i>lsn</i></p>
<p>In <b>--start</b> mode, start replication from the given LSN. For details on the effect of this, see the documentation in Chapter 47 and Section 54.4. Ignored in other modes.</p>
<p><b>--if-not-exists</b></p>
<p>Do not error out when <b>--create-slot</b> is specified and a slot with the specified name already exists.</p>
<p><b>-n</b> <br/> <b>--no-loop</b></p>
<p>When the connection to the server is lost, do not retry in a loop, just exit.</p>
<p><b>-o </b><b></b><i>name</i><b>[=</b><b></b><i>value</i><b>]</b> <br/> <b>--option=</b><b></b><i>name</i><b>[=</b><b></b><i>value</i><b>]</b></p>
<p>Pass the option <i>name</i> to the output plugin with, if specified, the option value <i>value</i>. Which options exist and their effects depends on the used output plugin.</p>
<p><b>-P </b><b></b><i>plugin</i> <br/> <b>--plugin=</b><b></b><i>plugin</i></p>
<p>When creating a slot, use the specified logical decoding output plugin. See Chapter 47. This option has no effect if the slot already exists.</p>
<p><b>-s </b><b></b><i>interval_seconds</i> <br/> <b>--status-interval=</b><b></b><i>interval_seconds</i></p>
<p>This option has the same effect as the option of the same name in <b>pg_receivewal</b>(1). See the description there.</p>
<p><b>-S </b><b></b><i>slot_name</i> <br/> <b>--slot=</b><b></b><i>slot_name</i></p>
<p>In <b>--start</b> mode, use the existing logical replication slot named <i>slot_name</i>. In <b>--create-slot</b> mode, create the slot with this name. In <b>--drop-slot</b> mode, delete the slot with this name.</p><p>This parameter is required for any of actions.</p> <p><b>-t</b> <br/> <b>--enable-two-phase</b> <br/> <b>--two-phase</b> (deprecated)</p>
<p>Enables decoding of prepared transactions. This option may only be specified with <b>--create-slot</b>.</p>
<p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Enables verbose mode.</p>
<p>The following command-line options control the database connection parameters.</p>
<p><b>-d </b><b></b><i>dbname</i> <br/> <b>--dbname=</b><b></b><i>dbname</i></p>
<p>The database to connect to. See the description of the actions for what this means in detail. The <i>dbname</i> can be a connection string. If so, connection string parameters will override any conflicting command line options.</p><p>This parameter is required for <b>--create-slot</b> and <b>--start</b>.</p> <p><b>-h </b><b></b><i>hostname-or-ip</i> <br/> <b>--host=</b><b></b><i>hostname-or-ip</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket. The default is taken from the <b>PGHOST</b> environment variable, if set, else a Unix domain socket connection is attempted.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections. Defaults to the <b>PGPORT</b> environment variable, if set, or a compiled-in default.</p>
<p><b>-U </b><b></b><i>user</i> <br/> <b>--username=</b><b></b><i>user</i></p>
<p>User name to connect as. Defaults to current operating system user name.</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force pg_recvlogical to prompt for a password before connecting to a database.</p><p>This option is never essential, since pg_recvlogical will automatically prompt for a password if the server demands password authentication. However, pg_recvlogical will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p> <p>The following additional options are available:</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the pg_recvlogical version and exit.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about pg_recvlogical command line arguments, and exit.</p> <h2>EXIT STATUS</h2>
<p>pg_recvlogical will exit with status 0 when terminated by the SIGINT or SIGTERM signal. (That is the normal way to end it. Hence it is not an error.) For fatal errors or other signals, the exit status will be nonzero.</p> <h2>ENVIRONMENT</h2>
<p>This utility, like most other PostgreSQL utilities, uses the environment variables supported by libpq (see Section 32.15).</p>
<p>The environment variable <b>PG_COLOR</b> specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p> <h2>NOTES</h2>
<p>pg_recvlogical will preserve group permissions on the output files if group permissions are enabled on the source cluster.</p> <h2>EXAMPLES</h2>
<p>See Section 47.1 for an example.</p> <h2>SEE ALSO</h2>
<p><b>pg_receivewal</b>(1)</p>
