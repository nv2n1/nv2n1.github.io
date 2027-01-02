---
title: "make_multiple_custom_sandbox(1)"
name: "make_multiple_custom_sandbox"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_multiple_custom_sandbox/"
description: "MySQL::Sandbox – Quickly installs one or more MySQL servers (or forks) in the same host, either standalone or in groups"
---

<p>MySQL::Sandbox – Quickly installs one or more MySQL servers (or forks) in the same host, either standalone or in groups</p> <h2>SYNOPSIS</h2>
<pre><code> make_sandbox /path/to/MySQL-VERSION.tar.gz
 export SANDBOX_BINARY=$HOME/opt/mysql
 make_sandbox --export_binaries /path/to/MySQL-VERSION.tar.gz
 make_sandbox $SANDBOX_BINARY/VERSION
 make_sandbox VERSION</code></pre><h2>WARNING</h2>
<p>This project is replaced by dbdeployer &lt;https://github.com/datacharmer/dbdeployer&gt;, which is now GA. It can already support almost all MySQL-Sandbox features, plus a few new ones. In the near future, this project will be supported only with bug fixes, but the development of new feature and the support for newer versions of MySQL will only continue in dbdeployer.</p> <h2>PURPOSE</h2>
<p>This package is a sandbox for testing features under any version of MySQL from 3.23 to 8.0 (and any version of MariaDB.)</p>
<p>It will install one node under your home directory, and it will provide some useful commands to start, use and stop this sandbox.</p>
<p>With this package you can play with new MySQL releases without needing to use other computers. The server installed in the sandbox use non-standard data directory, ports and sockets, so they won't interfere with existing MYSQL installations.</p> <h2>INSTALLATION</h2>
<p>MySQL Sandbox installs as a normal Perl Module. Since its purpose is to install side servers in user space, you can install it as root (default) or as an unprivileged user. In this case, you need to set the PERL5LIB and PATH variables.</p>

<pre>   # as root
   perl Makefile.PL 
   make
   make test
   make install
   # as normal user
   export PATH=$HOME/usr/local/bin:$PATH
   export PERL5LIB=$HOME/usr/local/lib/perl5/site_perl/x.x.x
   perl Makefile.PL PREFIX=$HOME/usr/local
   make
   make test
   make install
</pre>
<p>Notice that PERL5LIB could be different in various operating systems. If you opt for this installation method, you must adapt it to your operating system path and Perl version.</p>
<p>See also under &quot;TESTING&quot; for more options before running 'make test'</p> <h2>MAKING SANDBOXES</h2> <h3>Single server sandbox</h3>
<p>The easiest way to make a sandbox is</p>
<dl> 
<dt>1.</dt> 
<dd>download the sandbox package and install it as instructed above</dd> 
<dt>2.</dt> 
<dd>download a MySQL binary tarball</dd> 
<dt>3.</dt> 
<dd>run this command  <pre>   $ make_sandbox  /path/to/mysql-X.X.XX-osinfo.tar.gz
    </pre> </dd>
</dl>
<p>That's all it takes to get started. The Sandbox will ask you for confirmation, and then it will tell you where it has installed your server.</p>
<p>By default, the sandbox creates a new instance for you under</p>

<pre>   $SANDBOX_HOME/msb_X_X_XX
</pre> <h3>Making a replication sandbox</h3>
<p>It's as easy as making a single sandbox</p>

<pre>   $ make_replication_sandbox /path/to/mysql-X.X.XX-osinfo.tar.gz
</pre>
<p>This will create a new instance of one master and two slaves</p>

<pre>   under $SANDBOX_HOME/rsandbox_X_X_XX
</pre> <h3>Circular replication</h3>
<p>It requires an appropriate option when you start a replication sandbox</p>

<pre>   $ make_replication_sandbox --circular=4 /path/to/mysql-X.X.XX-osinfo.tar.gz
</pre>
<p>This will create a replication system with three servers connected by circular replication. A handy shortcut is &quot;--master_master&quot;, which will create a circular replication system of exactly two members.</p> <h3>Multiple sandboxes</h3>
<p>You can create a group of sandboxes without any replication among its members. If you need three servers of the same version, you can use</p>

<pre> $ make_multiple_sandbox /path/to/tarball
</pre>
<p>If you need servers of different versions in the same group, you may like</p>

<pre> $ make_multiple_custom_sandbox /path/to/tarball1 path/to/tarball2 /path/to/tb3
</pre>
<p>Assuming that each tarball is from a different version, you will group three servers under one directory, with the handy sandbox scripts to manipulate them.</p> <h3>Creating a sandbox from source</h3>
<p>If you want to create a sandbox from the code that you have just compiled, but you don't want to install, there is a script that makesa binary tarball for you and installs a sandbox in one go.</p>

<pre> $ make_sandbox_from_source {SOURCE_DIRECTORY} {sandbox_type} [options]
</pre>
<p>The first parameters is the directory where you have successfully run &quot;./configure &amp;&amp; make&quot;. The second parameter is what kind of sandbox you want to create: One of the following:</p>

<pre>  * single
  * multiple
  * replication
  * circular
</pre>
<p>You can then add all the options you need at the end. For example:</p>

<pre> $ make_sandbox_from_source $HOME/build/5.0 single --export_binaries --check_port
</pre>
<p>or</p>

<pre> $ make_sandbox_from_source $HOME/build/5.0 replication --how_many_slaves=5
</pre>
<p>If you call this program several times from the same directory, it will check if the compiled binaries are newer than the extracted ones, and if they aren't, it will reuse the ones created during the previous run, thus saving time and CPU.</p> <h3>Creating a sandbox from already installed binaries</h3>
<p>The script &quot;make_sandbox_from_installed&quot; tries to create a sandbox using already installed binaries. Since these binaries can be in several different places, the script creates a container with symbolic links, where the binaries (their links, actually) are arranged as MySQL Sandbox expects them to be.</p>
<p>To use this version, change directory to a place where you want to store this symbolic links container, and invoke</p>

<pre>  make_sandbox_from_installed X.X.XX [options]
</pre>
<p>where X.X.XX is the version number. You can then pass any options accepted by make_sandbox.</p> <h3>Defaults and shortcuts</h3>
<p>If you use sandboxes often, instead of pointing to a tarball you can set a directory containing expanded tarballs. By default, the sandbox looks under $HOME/opt/mysql and /opt/mysql</p>
<p>The expanded tarballs must be named with the full version. e.g.</p>

<pre>  $HOME/opt/mysql/5.0.64 
  /opt/mysql/5.1.24
</pre>
<p>If you have such an organization, then you can invoke every sandbox script with this abridged syntax:</p>

<pre>  make_sandbox 5.0.64
  make_replication_sandbox 5.1.25
  make_multiple_custom_sandbox 5.0.64 5.1.25
</pre>
<p>If you use some options frequently, it would make sense to add them to the default option file, which is $HOME/.msandboxrc</p> <h3>Fine tuning</h3>
<p>Every sandbox script will give you additional information if you invoke it with the &quot;--help&quot; option.</p>
<p>When creating a single sandbox, you can pass to the new server most any option that can be used in a my.cnf file, in addition to specific sandbox options.</p>
<p>Multiple and replication sandboxes, for example, accept a --how_many_slaves=X or --how_many_nodes=X option, allowing you to create very large groups.</p> <h3>SANDBOX HOME</h3>
<p>Unless you override the defaults, sandboxes are created inside a directory that servers two purposes:</p>
<ul> <li>further isolates the sandboxes, and keep them under easy control if you are in the habit of creating many of them;</li> <li>provides a set of handy super-commands, which can be passed to all the sandboxes. Running &quot;$SANDBOX_HOME/stop_all&quot; you will stop all servers of all sandboxes, single or groups, below that directory.</li>
</ul> <h2>USING A SANDBOX</h2>
<p>Change directory to the newly created one (default: $SANDBOX_HOME/msb_VERSION for single sandboxes)</p>
<p>The sandbox directory of the instance you just created contains some handy scripts to manage your server easily and in isolation.</p>
<dl> 
<dt>start</dt> 
 
<dt>restart</dt> 
 
<dt>stop</dt> 
<dd>&quot;./start&quot;, &quot;./restart&quot;, and &quot;./stop&quot; do what their name suggests. &quot;start&quot; and &quot;restart&quot; accept parameters that are eventually passed to the server. e.g.:  <pre>  ./start --skip-innodb
  ./restart --event-scheduler=disabled
    </pre> </dd> 
<dt>use</dt> 
<dd>&quot;./use&quot; calls the command line client with the appropriate parameters,</dd> 
<dt>clear</dt> 
<dd>&quot;./clear&quot; stops the server and removes everything from the data directory, letting you ready to start from scratch.</dd> 
<dt>multiple server sandbox</dt> 
<dd>On a replication sandbox, you have the same commands, with a &quot;_all&quot; suffix, meaning that you propagate the command to all the members. Then you have &quot;./m&quot; as a shortcut to use the master, &quot;./s1&quot; and &quot;./s2&quot; to access the slaves (and &quot;s3&quot;, &quot;s4&quot; ... if you define more). <p>In group sandboxes without a master slave relationship (circular replication and multiple sandboxes) the nodes can be accessed by ./n1, ./n2, ./n3, and so on.</p> </dd>
</dl> <dl> 
<dt>start_all</dt> 
 
<dt>restart_all</dt> 
 
<dt>stop_all</dt> 
 
<dt>use_all</dt> 
 
<dt>clear_all</dt> 
 
<dt>m</dt> 
 
<dt>s1,s2</dt> 

</dl>  <h3>Database users</h3>
<p>There are 2 database users installed by default:</p>

<pre> +-----------------+-------------+-------------------------------+
 |  user name      | password    | privileges                    |
 +-----------------+-------------+-------------------------------+
 |  root@localhost | msandbox    | all on *.* with grant option  |
 |  msandbox@%     | msandbox    | all on *.*                    |
 |  rsandbox@127.% | rsandbox    | REPLICATION SLAVE             |
 |                 |             | (only replication sandboxes)  |
 +-----------------+-------------+-------------------------------+
</pre> <h3>Ports and sockets</h3>
<p>Ports are created from the server version. a 5.1.25 server will use port 5125, unless you override the default. Replicated and group sandboxes add a delta number to the version figure, to avoid clashing with single installations.</p>
<p>(note: ports can be overridden using -P option during install)</p>

<pre> +--------+-----------------------------+
 | port   | socket                      |
 +--------+-----------------------------+
 |  3310  | /tmp/mysql_sandbox3310.sock |
 +--------+-----------------------------+
</pre> <h3>Searching for free ports</h3>
<p>MySQL Sandbox uses a fairly reasonable system of default ports that guarantees the usage of unused ports most of the times. If you are creating many sandboxes, however, especially if you want several sandboxes using the same versions, collisions may happen. In these cases, you may ask for a port check before installing, thus making sure that your sandbox is really not conflicting with anything.</p>
<p><i>Single sandbox port checking</i></p>
<p>The default behavior when asking to install a sandbox over an existing one is to abort. If you specify the &quot;--force&quot; option, the old sandbox will be saved as 'old_data' and a new one created. Instead, using the &quot;--check_port&quot; option, MySQL Sandbox searches for the first available unused port, and uses it. It will also create a non conflicting data directory. For example</p>

<pre> make_sandbox 5.0.79
 # creates a sandbox with port 5079 under $SANDBOX_HOME/msb_5_0_79
</pre>
<p>A further call to the same command will be aborted unless you specify either &quot;--force&quot; or &quot;--check_port&quot;.</p>

<pre> make_sandbox 5.0.79 -- --force
 # Creates a sandbox with port 5079 under $SANDBOX_HOME/msb_5_0_79
 # The contents of the previous data directory are saved as 'old_data'.
 make_sandbox 5.0.79 -- --check_port
 # Creates a sandbox with port 5080 under $SANDBOX_HOME/msb_5_0_79_a
 make_sandbox 5.0.79 -- --check_port
 # Creates a sandbox with port 5081 under $SANDBOX_HOME/msb_5_0_79_b
</pre>
<p>Notice that this option is disabled when you use a group sandbox (replication or multiple). Even if you set NODE_OPTIONS=--check_port, it won't be used, because every group sandbox invokes make_sandbox with the --no_check_port option.</p>
<p><i>Multiple sandbox port checking</i></p>
<p>When you create a multiple sandbox (make_replication_sandbox, make_multiple_sandbox, make_multiple_custom_sandbox) the default behavior is to overwrite the existing sandbox without asking for confirmation. The rationale is that a multiple sandbox is definitely more likely to be a created only for testing purposes, and overwriting it should not be a problem. If you want to avoid overwriting, you can specify a different group name (&quot;--replication_directory&quot; &quot;--group_directory&quot;), but this will use the same base port number, unless you specify &quot;--check_base_port&quot;.</p>

<pre> make_replication_sandbox 5.0.79
 # Creates a replication directory under $SANDBOX_HOME/rsandbox_5_0_79
 # The default base_port is 7000
 make_replication_sandbox 5.0.79
 # Creates a replication directory under $SANDBOX_HOME/rsandbox_5_0_79
 # overwriting the previous one. The default base port is still 7000
 # WRONG
 make_replication_sandbox --check_base_port 5.0.79
 # Creates a replication directory under $SANDBOX_HOME/rsandbox_5_0_79
 # overwriting the previous one. 
 # WRONG
 make_replication_sandbox --replication_directory=newdir 5.0.79
 # Created a replication directory under $SANDBOX_HOME/newdir.
 # The previous one is preserved, but the new sandbox does not start
 # because of port conflict.
 # RIGHT
 make_replication_sandbox --replication_directory=newwdir \
    --check_base_port 5.0.79
 # Creates a replication directory under $SANDBOX_HOME/newdir
 # The previous one is preserved. No conflicts happen
</pre> <h3>Environment variables</h3>
<p>All programs in the Sandbox suite recognize and use the following variables:</p>

<pre> * HOME the user's home directory; ($HOME)
 * SANDBOX_HOME the place where the sandboxes are going to be built. 
   ($HOME/sandboxes by default)
 * USER the operating system user;
 * PATH the execution path;
 * if SBDEBUG if set, the programs will print debugging messages
</pre>
<p>In addition to the above, make_sandbox will use <br/> * SANDBOX_BINARY or BINARY_BASE <br/> the directory containing the installation server binaries <br/> (default: $HOME/opt/mysql)</p>
<p>make_replication_sandbox will recognize the following <br/> * MASTER_OPTIONS additional options to be passed to the master <br/> * SLAVE_OPTIONS additional options to be passed to each slave <br/> * NODE_OPTIONS additional options to be passed to each node</p>
<p>The latter is also recognized by make_multiple_custom_sandbox and make_multiple_sandbox</p>
<p>The test suite, &quot;test_sandbox&quot;, recognizes two environment variables</p>

<pre> * TEST_SANDBOX_HOME, which sets the path where the sandboxes are
   installed, if the default $HOME/test_sb is not suitable. It is used
   when you test the package with 'make test'
 * PRESERVE_TESTS. If set, this variable prevents the removal of test
   sandboxes created by test_sandbox. It is useful to inspect sandboxes
   if a test fails.
</pre> <h3>msb - the Sandbox shortcut</h3>
<p>When you have many sandboxes, even the simple exercise of typing the path to the appropriate 'use' script can be tedious and seemingly slow.</p>
<p>If saving a few keystrokes is important, you may consider using &quot;msb&quot;, the sandbox shortcut. You invoke 'msb' with a version number, without dots or underscores. The shortcut script will try its best at finding the right directory.</p>

<pre>  $ msb 5135
  # same as calling 
  # $SANDBOX_HOME/msb_5_1_35/use
</pre>
<p>Every option that you use after the version is passed to the 'use' script.</p>

<pre>  $ msb 5135 -e &quot;SELECT VERSION()&quot;
  # same as calling 
  # $SANDBOX_HOME/msb_5_1_35/use -e &quot;SELECT VERSION()&quot;
</pre>
<p>Prepending a &quot;r&quot; to the version number indicates a replication sandbox. If the directory is found, the script will call the master.</p>

<pre>  $ msb r5135
  # same as calling 
  # $SANDBOX_HOME/rsandbox_5_1_35/m
</pre>
<p>To use a slave, use the corresponding number immediately after the version.</p>

<pre>  $ msb r5135 2
  # same as calling 
  # $SANDBOX_HOME/rsandbox_5_1_35/s2
</pre>
<p>Options for the destination script are added after the node indication.</p>

<pre>  $ msb r5135 2 -e &quot;SELECT 1&quot;
  # same as calling 
  # $SANDBOX_HOME/rsandbox_5_1_35/s2 -e &quot;SELECT 1&quot;
</pre>
<p>Similar to replication, you can call multiple sandboxes, using an 'm' before the version number.</p>

<pre>  $ msb m5135
  # same as calling 
  # $SANDBOX_HOME/multi_msb_5_1_35/n1
  $ msb m5135 2
  # same as calling 
  # $SANDBOX_HOME/multi_msb_5_1_35/n2
</pre>
<p>If your sandbox has a non-standard name and you pass such name instead of a version, the script will attempt to open a single sandbox with that name.</p>

<pre>  $ msb testSB
  # same as calling 
  # $SANDBOX_HOME/testSB/use
</pre>
<p>If the identified sandbox is not active, the script will attempt to start it.</p>
<p>This shortcut script doesn't deal with any sandbox script other than the ones listed in the above examples.</p>
<p>But the msb can do even more. If you invoke it with a dotted version number, the script will run the appropriate make*sandbox script and then use the sandbox itself.</p>

<pre>  $ msb 5.1.35
  # same as calling 
  # make_sandbox 5.1.35 -- --no_confirm
  # and then
  # $SANDBOX_HOME/msb_5_1_35/use
</pre>
<p>It works for group sandboxes as well.</p>

<pre>  $ msb r5.1.35
  # same as calling 
  # make_replication_sandbox 5.1.35 
  # and then
  # $SANDBOX_HOME/rsandbox_5_1_35/m
</pre>
<p>And finally, it also does What You Expect when using a tarball instead of a version.</p>

<pre>  $ msb mysql-5.1.35-YOUR_OS.tar.gz
  # creates and uses a single sandbox from this tarball
  $ msb r mysql-5.1.35-YOUR_OS.tar.gz
  # creates and uses a replication sandbox from this tarball
  $ msb m mysql-5.1.35-YOUR_OS.tar.gz
  # creates and uses a multiple sandbox from this tarball
</pre>
<p>Using a MySQL server has never been easier.</p> <h2>Custom commands during installation</h2>
<p>Starting with version 3.1.07 the installation of each sandbox supports the execution of shell and SQL commands during the installation. You can use the following commands:</p>

<pre>    ## SQL statements
    * --pre_grants_sql=query : runs 'query' before loading the grants.
    * --pre_grants_file=filename : runs SQL file 'filename' before loading the grants.
    * --post_grants_sql=query : runs 'query' after the loading the grants.
    * --post_grants_file=filename : runs SQL file 'filename' before loading the grants.
    * --load_plugin=plugin[:plugin_file_name] : loads the given plugin
</pre>
<p>The output of the SQL commands is sent to standard output. If the option --no_show was selected, then the the client is called without options. If --no_show was not selected (default), then the client is called with -t -v, so that the output is shown in table format.</p>

<pre>    ## Shell commands
    * --pre_start_exec=command  : runs 'command' after the installation, before the server starts
    * --pre_grants_exec=command : runs 'command' after the server starts, before loading the grants.
    * --post_grants_exec=command : runs 'command' after the loading the grants.
</pre>
<p>For each shell call, the following variables are filled:</p>

<pre>        SANDBOX_DIR   =  sandbox directory;
        BASEDIR       =  base directory for the sandbox binaries
        DB_DATADIR    =  data directory
        MY_CNF        =  configuration file
        DB_PORT       =  database port
        DB_USER       =  database user
        DB_PASSWORD   =  database password
        DB_SOCKET     =  database socket
        MYSQL_VERSION =  MySQL version (e.g. 5.7.12)
        MYSQL_MAJOR   =  Major part of the version (e.g 5)
        MYSQL_MINOR   =  Minor part of the version (e.g 7)
        MYSQL_REV     =  Revision part of the version (e.g 12)
        EXEC_STAGE    =  Stage of the execution (pre_start_exec, pre_grants_exec, post_grants_exec)
</pre>
<p>The order of execution during the installation is the following:</p>

<pre>    * server installation (mysql_install_db or mysqld --initialize)
        * pre_start_exec
    * server start
        * pre_grants_exec
        * pre_grants_sql (includes load_plugin calls)
        * pre_grants_file
    * load grants
        * post_grants_exec
        * post_grants_sql
        * post_grants_file
</pre> <h2>SBTool the Sandbox helper</h2>
<p>The Sandbox Helper, &quot;sbtool&quot;, is a tool that allows administrative operations on already existing sandboxes. It does a number of important tasks that are not available at creation time or that would require too much manual labor.</p>

<pre>    usage: sbtool [options] 
    -o     --operation       (s) &lt;&gt; - what task to perform
         'info'     returns configuration options from a Sandbox
         'copy'     copies data from one Sandbox to another
         'ports'    lists ports used by the Sandbox
         'tree'     creates a replication tree
         'move'     moves a Sandbox to a different location
         'range'    finds N consecutive ports not yet used by the Sandbox
         'port'     Changes a Sandbox port
         'delete'   removes a sandbox completely
         'preserve' makes a sandbox permanent
         'unpreserve' makes a sandbox NOT permanent
         'plugin'   installs a given plugin
    -s     --source_dir      (s) &lt;&gt; - source directory for move,copy
    -d     --dest_dir        (s) &lt;&gt; - destination directory for move,copy
    -n     --new_port        (s) &lt;&gt; - new port while moving a sandbox
    -u     --only_used       (-) &lt;&gt; - for &quot;ports&quot; operation, shows only the used ones
    -i     --min_range       (i) &lt;5000&gt; - minimum port when searching for available ranges
    -x     --max_range       (i) &lt;64000&gt; - maximum port when searching for available ranges
    -z     --range_size      (i) &lt;10&gt; - size of range when searching for available port range
    -f     --format          (s) &lt;text&gt; - format for &quot;ports&quot; and &quot;info&quot;
         'perl'     fully structured information in Perl code
         'text'     plain text dump of requested information
    -p     --search_path     (s) &lt;/Users/gmax/sandboxes&gt; - search path for ports and info
    -a     --all_info        (-) &lt;&gt; - print more info for &quot;ports&quot; operation
           --tree_nodes      (s) &lt;&gt; - description of the tree (x-x x x-x x|x x x|x x)
           --mid_nodes       (s) &lt;&gt; - description of the middle nodes (x x x)
           --leaf_nodes      (s) &lt;&gt; - description of the leaf nodes (x x|x x x|x x)
           --tree_dir        (s) &lt;&gt; - which directory contains the tree nodes
           --plugin          (s) &lt;&gt; - which plugin needs to be installed
           --plugin_file     (s) &lt;&gt; - which plugin template file should be used
    -v     --verbose         (-) &lt;&gt; - prints more info on some operations
    -h     --help            (-) &lt;1&gt; - this screen
</pre> <h3>sbtool - Informational options</h3>
<p><i>sbtool -o info</i></p>
<p>Returns configuration options from a Sandbox (if specified) or from all sandboxes under $SANDBOX_HOME (default). You can use &quot;--search_path&quot; to tell sbtool where to start. The return information is formatted as a Perl structure.</p>
<p><i>sbtool -o ports</i></p>
<p>Lists ports used by the Sandbox. Use &quot;--search_path&quot; to tell sbtool where to start looking (default is $SANDBOX_HOME). You can also use the &quot;--format&quot; option to influence the outcome. Currently supported are only 'text' and 'perl'. If you add the &quot;--only_used&quot; option, sbtool will return only the ports that are currently open.</p>
<p><i>sbtool -o range</i></p>
<p>Finds N consecutive ports not yet used by the Sandbox. It uses the same options used with 'ports' and 'info'. Additionally, you can define the low and high boundaries by means of &quot;--min_range&quot; and &quot;--max_range&quot;. The size of range to search is 10 ports by default. It can be changed with &quot;--range_size&quot;.</p> <h3>sbtool - modification options</h3>
<p><i>sbtool -o port</i></p>
<p>Changes port to an existing Sandbox. This requires the options &quot;--source_dir&quot; and &quot;--new_port&quot; to complete the task. If the sandbox is running, it will be stopped.</p>
<p><i>sbtool -o copy</i></p>
<p>Copies data from one Sandbox to another. It only works on <b>single</b> sandboxes. It requires the &quot;--source_dir&quot; and &quot;--dest_dir&quot; options to complete the task. Both Source and destination directory must be already installed sandboxes. If any of them is still running, it will be stopped. If both source and destination directory point to the same directory, the command is not performed. At the end of the operation, all the data in the source sandbox is copied to the destination sandbox. Existing files will be overwritten. It is advisable, but not required, to run a &quot;./clear&quot; command on the destination directory before performing this task.</p>
<p><i>sbtool -o move</i></p>
<p>Moves a Sandbox to a different location. Unlike 'copy', this operation acts on the whole sandbox, and can move both single and multiple sandboxes. It requires the &quot;--source_dir&quot; and &quot;--dest_dir&quot; options to complete the task. If the destination directory already exists, the task is not performed. If the source sandbox is running, it will be stopped before performing the operation. After the move, all paths used in the sandbox scripts will be changed.</p>
<p><i>sbtool -o tree</i></p>
<p>Creates a replication tree, with one master, one or more intermediate level slaves, and one or more leaf node slaves for each intermediate level. To create the tree, you need to create a multiple nodes sandbox (using &quot;make_multiple_sandbox&quot;) and then use &quot;sbtool&quot; with the following options:</p>

<pre> * --tree_dir , containing the sandbox to convert to a tree
 * --master_node, containing the node that will be master
 * --mid_nodes, with a list of nodes for the intermediate level
 * --leaf_nodes, with as many lists as how many mid_nodes
   Each list is separated from the next by a pipe sign (|).
</pre>
<p>Alternatively, you can use the &quot;--tree_nodes&quot; option to describe all the tree at once.</p>
<p>For example, in a sandbox with 8 nodes, to define 1 as master node, nodes 2 and 3 as middle nodes, nodes 4, 5, and 6 as slaves of node 2 and nodes 7 and 8 as slaves of node 3, you can use either of the following:</p>

<pre> sbtool --tree_dir=/path/to/source \
    --master_node=1 \
    --mid_nodes='2 3'
    --leaf_nodes='4 5 6|7 8'
 sbtool --tree_dir=/path/to/source \
    --tree_nodes='1 - 2 3 - 4 5 6|7 8'
</pre>
<p><i>sbtool -o preserve</i></p>
<p>Makes a sandbox permanent. It requires the &quot;--source_dir&quot; option to complete the task. This command changes the 'clear' command within the requested sandbox, disabling its effects. The sandbox can't be erased using 'clear' or 'clear_all'. The 'delete' operation of sbtool will skip a sandbox that has been made permanent.</p>
<p><i>sbtool -o unpreserve</i></p>
<p>Makes a sandbox NOT permanent. It requires the &quot;--source_dir&quot; option to complete the task. This command cancels the changes made by a 'preserve' operation, making a sandbox erasable with the 'clear' command. The 'delete' operation can be performed successfully on an unpreserved sandbox.</p>
<p><i>sbtool -o delete</i></p>
<p>Removes a sandbox completely. It requires the &quot;--source_dir&quot; option to complete the task. The requested sandbox will be stopped and then deleted completely. WARNING! No confirmation is asked!</p>
<p><i>sbtool -o plugin</i></p>
<p>Installs a given plugin into a sandbox. It requires the &quot;--source_dir&quot; and &quot;--plugin&quot; options to complete the task. The plugin indicated must be defined in the plugin template file, which is by default installed in $SANDBOX_HOME. Optionally, you can indicate a different plugin template with the &quot;--plugin_file&quot; option. By default, sbtool looks for the plugin template file in the sandbox directory that is the target of the installation. If it is not found there, it will look at $SANDBOX_HOME before giving up with an error.</p>
<p>Plugin template</p>
<p>The Plugin template is a Perl script containing the definition of the templates you want to install. Each plugin must have at least one target <b>Server type</b>, which could be one of <i>all_servers</i>, <i>master</i>, or <i>slave</i>. It is allowed to have more than one target types in the same plugin.</p>
<p>Each server type, in turn, must have at least one section named <b>operation_sequence</b>, an array reference containing the list of the actions to perform. Such actions can be regular scripts in each sandbox (start, stop, restart, clear) or one of the following template sections:</p>
<dl> 
<dt>options_file</dt> 
<dd>It is the list of lines to add to an options file, under the &quot;[mysqld]&quot; label.</dd> 
<dt>sql_commands</dt> 
<dd>It is a list of queries to execute. Every query must have appropriate semicolons as required. If no semicolon are found in the list, no queries are executed.</dd> 
<dt>startup_file</dt> 
<dd>It is a file, named <i>startup.sql</i>, to be created under the data directory. It will contain the lines indicated in this section. You must remember to add a line 'init-file=startup.sql' to the options_file section.</dd>
</dl> <h2>TESTING</h2> <h3>test_sandbox</h3>
<p>The MySQL Sandbox comes with a test suite, called test_sandbox, which by default tests single,replicated, multiple, and custom installations of MySQL version 5.0.77 and 5.1.32.You can override the version being tested by means of command line options:</p>

<pre> test_sandbox --versions=5.0.67,5.1.30
</pre>
<p>or you can specify a tarball</p>

<pre> test_sandbox --versions=/path/to/mysql-tarball-5.1.31.tar.gz
 test_sandbox --tarball=/path/to/mysql-tarball-5.1.31.tar.gz
</pre>
<p>You can also define which tests you want to run:</p>

<pre>  test_sandbox --tests=single,replication
</pre> <h3>Test isolation</h3>
<p>The tests are not performed in the common $SANDBOX_HOME directory, but on a separate directory, which by default is &quot;$HOME/test_sb&quot;. To avoid interferences, before the tests start, the application runs the &quot;$SANDBOX_HOME/stop_all&quot; command. The test directory is considered to exist purely for testing purposes, and it is erased several times while running the suite. Using this directory to store valuable data is higly risky.</p> <h3>Tests during installation</h3>
<p>When you build the package and run</p>

<pre>  make test
</pre>
<p>test_sandbox is called, in addition to many other tests in the ./t directory, and the tests are performed on a temporary directory under &quot;$INSTALLATION_DIRECTORY/t/test_sb&quot;. By default, version 5.6.26 is used. If this version is not found in &quot;$HOME/opt/mysql/&quot;, the test is skipped. You can override this option by setting the TEST_VERSION environment variable.</p>

<pre>  TEST_VERSION=5.7.9 make test
  TEST_VERSION=$HOME/opt/mysql/5.7.9 make test
  TEST_VERSION=/path/to/myswl-tarball-5.7.9.tar.gz make test
</pre> <h3>User defined tests</h3>
<p>Starting with version 2.0.99, you can define your own tests, and run them by</p>

<pre>  $ test_sandbox --user_test=file_name
</pre>
<p><i>simplified test script</i></p>
<p>Inside your test file, you can define test actions. There are two kind of tests: shell and sql the test type is defined by a keyword followed by a colon.</p>
<p>The 'shell' test requires a 'command', which is passed to a shell. The 'expected' label is a string that you expect to find within the shell output. If you don't expect anything, you can just say &quot;expected = OK&quot;, meaning that you will be satisfied with a ZERO exit code reported by the operating system. The 'msg' is the description of the test that is shown to you when the test runs.</p>

<pre>  shell:
  command  = make_sandbox 5.1.30 -- --no_confirm
  expected = sandbox server started
  msg      = sandbox creation
</pre>
<p>The 'sql' test requires a 'path', which is the place where the test engine expects to find a 'use' script. The 'query' is passed to the above mentioned script and the output is captured for further processing. The 'expected' parameter is a string that you want to find in the query output. The 'msg' parameter is like the one used with the 'shell' test.</p>

<pre>  sql:
  path    = $SANDBOX_HOME/msb_5_1_30
  query   = select version()
  expected = 5.1.30
  msg      = checking version
</pre>
<p>All strings starting with a $ are expanded to their corresponding environment variables. For example, if $SANDBOX_HOME is /home/sb/tests, the line</p>

<pre>  command  = $SANDBOX_HOME/msb_5_1_30/stop
</pre>
<p>will expand to:</p>

<pre>  command = /home/sb/tests/msb_5_1_30/stop
</pre>
<p><i>Perl based test scripts</i></p>
<p>In addition to the internal script language, you can also define perl scripts, which will be able to use the $sandbox_home global variable and to call routines defined inside test_sandbox. (see list below) To be identified as a Perl script, the user defined test must have the extension &quot;.sb.pl&quot;</p>
<dl> 
<dt><b>ok_shell()</b></dt> 
<dd>The &quot;ok_shell&quot; function requires a hash reference containing the following labels: A 'command', which is passed to a shell. The 'expected' label is a string that you expect to find within the shell output. If you don't expect anything, you can just say &quot;expected = OK&quot;, meaning that you will be satisfied with a ZERO exit code reported by the operating system. The 'msg' is the description of the test that is shown to you when the test runs.  <pre>  ok_shell($hashref)
  ok_shell({
        command  =&gt; 'make_sandbox 5.1.30 --no_confirm',
        expected =&gt; 'sandbox server started',
        msg      =&gt; 'sandbox creation',
        })
    </pre> </dd> 
<dt><b>ok_sql()</b></dt> 
<dd>The &quot;ok_sql&quot; function requires a hashref containing the following labels: A 'path', which is the place where the test engine expects to find a 'use' script. The 'query' is passed to the above mentioned script and the output is captured for further processing. The 'expected' parameter is a string that you want to find in the query output. The 'msg' parameter is like the one used with the ok_exec function.</dd> 
<dt><b>get_bare_version()</b></dt> 
<dd>This function accepts one parameter, which can be either a MySQL tarball name or a version, and returns the bare version found in the input string. If called in list mode, it returns also a normalized version string with dots replaced by underscores.  <pre>    my $version = get_bare_version('5.1.30'); 
    # returns '5.1.30'
    my $version = get_bare_version('mysql-5.1.30-OS.tar.gz'); 
    # returns '5.1.30'
    my ($version,$dir_name) = get_bare_version('mysql-5.1.30-OS.tar.gz'); 
    # returns ('5.1.30', '5_1_30')
    </pre> </dd> 
<dt>ok</dt> 
<dd>This is a low level function, similar to the one provided by Test::More. You should not need to call this one directly, unless you want to fine tuning a test. <p>See the test script t/start_restart_arguments.sb.pl as an example</p> </dd>
</dl> <h2>REQUIREMENTS</h2>
<p>To use this package you need at least the following:</p>
<ul> <li>Linux or Mac OSX operating system (it may work in other *NIX OSs, but has not been tested)</li> <li>A binary tarball of MySQL 3.23 or later</li> <li>Perl 5.8.1 or later</li> <li>Bash shell</li>
</ul> <h2>COPYRIGHT</h2>
<p>Version 3.1</p>
<p>Copyright (C) 2006-2018 Giuseppe Maxia</p>
<p>Home Page https://github.com/datacharmer</p> <h2>LEGAL NOTICE</h2>
<pre>   Copyright 2006-2018 Giuseppe Maxia
   Licensed under the Apache License, Version 2.0 (the &quot;License&quot;);
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at
       http://www.apache.org/licenses/LICENSE-2.0
   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an &quot;AS IS&quot; BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
</pre>
