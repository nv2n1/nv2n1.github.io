---
title: "git-annex-sim(1)"
name: "git-annex-sim"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-sim/"
description: "git-annex-sim – simulate a network of repositories"
---

<p>git-annex-sim – simulate a network of repositories</p> <h2>SYNOPSIS</h2>
<p>git annex sim start [my.sim]</p><p>git annex sim command</p><p>git annex sim show</p><p>git annex sim end</p><p>git annex sim run my.sim</p><h2>DESCRIPTION</h2>
<p>This command simulates the behavior of git-annex in a network of repositories, determining which files would reach which repositories according to the configuration of preferred content, numcopies, trust level, etc.</p>
<p>The input to the simulation is a sim file, and/or sim commands that are run after starting it. These are in the form &quot;git annex sim command&quot; with the command in the same format used in the sim file (see sim commands list below). For example, &quot;git annex sim step 1&quot; runs the simulation one step.</p>
<p>The simulation keeps a log as it runs, which contains the entire simulation input, as well as the actions performed in the simulation, and the results of the simulation. Use &quot;git-annex sim show&quot; to display the log. This allows re-running the same simulation later, as well as analyzing the results of the simulation.</p>
<p>Use &quot;git annex sim end&quot; to finish the simulation, and clean up.</p>
<p>As a convenience, to run a sim from a file, and then stop it, use &quot;git-annex sim run&quot;. If there is a problem running the sim, it will be shown before it is stopped.</p>
<p>Note that interrupting this command while it is running may leave the simulation in an inconsistent state. And running multiple sim commands at the same time can as well, although it is safe to run &quot;git annex sim visit&quot; while running other sim commands.</p> <h2>THE SIM FILE</h2>
<p>This text file is used to configure the simulation and also to report on the results of the simulation. Each line takes the form of a command followed by parameters to the command. Lines starting with &quot;#&quot; or &quot;--&quot; are comments.</p>
<p>Here is an example sim file:</p>
<p> <br/> # add repositories to the simulation and connect them as remotes <br/> init foo <br/> init bar <br/> connect foo &lt;-&gt; bar</p>
<p> <br/> # add a special remote <br/> initremote baz <br/> connect foo -&gt; baz &lt;- bar</p>
<p> <br/> # configure repositories <br/> numcopies 2 <br/> group foo client <br/> wanted foo standard <br/> group bar archive <br/> wanted bar standard <br/> wanted baz include=*.mp3</p>
<p> <br/> # add annexed files in the working tree to the simulation, as if they <br/> # were just added to repository foo <br/> addtree foo include=*.mp3 <br/> addtree foo include=*.jpg <br/> addtree foo include=bigfiles/</p>
<p> <br/> # add simulated annexed files <br/> add bigfile 100gb bar <br/> add hugefile 10tb foo</p>
<p> <br/> # run the simulation forward by ten steps <br/> step 10</p>
<p> <br/> # remove foo's remote bar and see if a new file added to foo reaches bar <br/> disconnect foo -&gt; bar <br/> add foo.mp3 2mb foo <br/> step 5</p> <h2>SIM COMMANDS</h2>
<p>This is the full set of commands that can be used in the sim file as well as passed to &quot;git annex sim&quot; while a simulation is running.</p>
<dl> 
<dt><b>init name</b></dt> 
<dd>Initialize a simulated repository, giving it a name that will be used in the simulation.</dd> 
<dt><b>initremote name</b></dt> 
<dd>Initialize a simulated special remote.</dd> 
<dt><b>use name here|remote|description|uuid</b></dt> 
<dd>Use an existing repository in the simulation, with its existing configuration (trust level, groups, preferred and required content, maxsize, and the groupwanted configuration of its groups).</dd> 
 
<dd>The repository is given a name for the purposes of the simulation. The repository to use can be specified by remote name, uuid, etc. Example: &quot;use myrepo here&quot;</dd> 
<dt><b>visit repo [command]</b></dt> 
<dd>Runs the specified shell command inside the simulated repository, and waits for it to exit.</dd> 
 
<dd>When no shell command is specified, it runs an interactive shell.</dd> 
 
<dd>The command is run in a git repository whosegit-annex branch contains the state of that simulated repository. This allows running any git-annex commands, such as <b>git-annex whereis</b> to examine the state of the simulation. You should avoid making any changes to git-annex state.</dd> 
<dt><b>connect repo [&lt;-|-&gt;|&lt;-&gt;] repo [...]</b></dt> 
<dd>Add a connection between two or more repositories. The arrow indicates which direction the connection runs, and it can be bidirectional. For example, &quot;connect foo -&gt; bar&quot; makes bar be a remote of foo, while &quot;connect foo &lt;-&gt; bar&quot; makes each be the remote of the other. A chain of connections can extend to many repositories, eg &quot;connect foo -&gt; bar -&gt; baz -&gt; foo&quot;</dd> 
<dt><b>disconnect repo [&lt;-|-&gt;|&lt;-&gt;] repo [...]</b></dt> 
<dd>Removes connections between repositories.</dd> 
 
<dd>For example, &quot;disconnect foo -&gt; bar&quot; makes foo no longer have bar as a remote.</dd> 
<dt><b>addtree repo expression</b></dt> 
<dd>Adds annexed files from the git repository to the simulation making them be present in the specified repository.</dd> 
 
<dd>The expression is a preferred content expression (see git-annex-preferred-content(1)) specifying which annexed files to add. While it is possible to include all or a large number of files this way, note that often it's more efficient to simulate a small quantity of files that have the particular properties you are interested in.</dd> 
 
<dd>When run in a subdirectory of the repository, only files in that subdirectory are considered for addition.</dd> 
 
<dd>This can be used with the same files more than once, to make multiple repositories in the simulation contain the same files.</dd> 
<dt><b>add filename size repo [repo ...]</b></dt> 
<dd>Create a simulated annexed file with the specified filename and size, that is present in the specified repository, or repositories.</dd> 
 
<dd>The size can be specified using any usual units, eg &quot;10mb&quot; or &quot;3.3terabytes&quot;</dd> 
 
<dd>The filename cannot contain a space.</dd> 
 
<dd>This stages a file in the index, so that regular git-annex commands can be used to query the state of the simulated annexed file. If there is already an annexed file by that name, it will be overwritten with the new file.</dd> 
 
<dd>Note that the simulation does not cover adding conflicting files to different repositories. The files in the simulation are the same across all simulated repositories.</dd> 
<dt>addmulti N suffix minsize maxsize repo [repo ...]</dt> 
<dd>Add multiple simulated annexed files, with random sizes in the range between minsize and maxsize.</dd> 
 
<dd>The files are named by combining the number, which starts at 1 and goes up to N, with the suffix.</dd> 
 
<dd>For example:</dd> 
 
<dd>addmulti 100 testfile.jpg 100kb 10mb foo</dd> 
 
<dd>That adds files named &quot;1testfile.jpg&quot;, 2testfile.jpg&quot;, etc.</dd> 
 
<dd>Note that adding a large number of files to the simulation can slow it down and make it use a lot of memory.</dd> 
<dt><b>step N</b></dt> 
<dd>Run the simulation forward by this many steps.</dd> 
 
<dd>On each step of the simulation, one file is either transferred or dropped, according to the preferred content and other configuration.</dd> 
 
<dd>If there are no more files that can be either transferred or dropped according to the current configuration, a message will be displayed to indicate that the simulation has stabilized.</dd> 
 
<dd>This also simulates git pull and git push being run in each repository, as needed in order to find additional things to do.</dd> 
<dt><b>stepstable N</b></dt> 
<dd>Run the simulation forward by this many steps, at which point it is expected to have stabilized.</dd> 
 
<dd>If the simulation does not stabilize, the command will exit with a nonzero exit state.</dd> 
<dt><b>action repo getwanted remote</b></dt> 
<dd>Simulate the repository getting files it wants from the remote.</dd> 
<dt><b>action repo dropunwanted</b></dt> 
<dd>Simulate the repository dropping files it does not want, when it is able to verify enough copies exist on remotes.</dd> 
<dt><b>action repo dropunwantedfrom remote</b></dt> 
<dd>Simulate the repository dropping files from the remote that the remote does not want, when it is able to verify enouh copies exist.</dd> 
<dt><b>action repo sendwanted remote</b></dt> 
<dd>Simulate the repository sending files that the remote wants to it.</dd> 
<dt><b>action repo gitpush remote</b></dt> 
<dd>Simulate the repository pushing the git-annex branch to the remote.</dd> 
<dt><b>action repo gitpull remote</b></dt> 
<dd>Simulate the repository pulling the git-annex branch from the remote.</dd> 
<dt><b>action repo pull remote</b></dt> 
<dd>Simulate the equivilant of git-annex-pull(1), by combining the actions gitpull, getwanted, and dropunwanted.</dd> 
<dt><b>action repo push remote</b></dt> 
<dd>Simulate the equivilant of git-annex-push(1) by combining the actions sendwanted, dropunwantedfrom, and gitpush.</dd> 
<dt><b>action repo sync remote</b></dt> 
<dd>Simulate the equivilant of git-annex-sync(1) by combining the actions gitpull, getwanted, sendwanted, dropunwanted, and gitpush.</dd> 
<dt><b>action [...] while action [...]</b></dt> 
<dd>Simulate running the two actions concurrently. While the simulation only actually simulates one thing happening at a time, when the actions each operate on multiple files, they will be interleaved randomly.</dd> 
 
<dd>Any number of actions can be combined this way.</dd> 
 
<dd>For example:</dd> 
 
<dd>action foo dropunwanted while action bar getwanted foo</dd> 
 
<dd>In this example, bar may or may not get a file before foo drops it.</dd> 
<dt><b>seed N</b></dt> 
<dd>Sets the random seed to a given number. Using this should make the results of the simulation deterministic. The output sim file always has the random seed included in it, so it can be used to replay the simulation.</dd> 
<dt><b>present repo file</b></dt> 
<dd>This indicates the expected state of the simulation at this point. The repository should contain the content of the file. If it does not, the discrepancy will be indicated on standard error, and the <b>git-annex sim</b> command will eventually exit nonzero.</dd> 
 
<dd>This is added to the output sim file as the simulation runs.</dd> 
<dt><b>notpresent repo file</b> </dt> 
<dd>This indicates the expected state of the simulation at this point. The repository should not contain the content of the file. If it does, the discrepancy will be indicated on standard error, and the <b>git-annex sim</b> command will eventually exit nonzero.</dd> 
 
<dd>This is added to the output sim file as the simulation runs.</dd> 
<dt><b>numcopies N</b></dt> 
<dd>Sets the desired number of copies. This is equivilant to git-annex-numcopies(1).</dd> 
 
<dd>Note that other configuration that sets numcopies, such as .gitattributes files, is not used by the simulation.</dd> 
<dt><b>mincopies N</b></dt> 
<dd>Sets the minimum number of copies. This is equivilant to git-annex-mincopies(1).</dd> 
<dt><b>trustlevel repo trusted|untrusted|semitrusted|dead</b></dt> 
<dd>Sets the trust level of the repository. This is equivilant to git-annex-trust(1), git-annex-untrust(1), etc.</dd> 
<dt><b>wanted repo expression</b></dt> 
<dd>Configure the preferred content of a repository. This is equivilant to git-annex-wanted(1).</dd> 
<dt><b>required repo expression</b></dt> 
<dd>Configure the required content of a repository. This is equivilant to git-annex-required(1).</dd> 
<dt><b>groupwanted group expression</b></dt> 
<dd>Configure the groupwanted expression. This is equivilant to git-annex-groupwanted(1).</dd> 
<dt><b>randomwanted repo term...</b></dt> 
<dd>Configure the preferred content of a repository to a random expression generated by combining a random selection of the provided terms with &quot;and&quot;, &quot;or&quot;, and &quot;not&quot;.</dd> 
 
<dd>For example, &quot;randomwanted foo exclude=*.x include=*.x largerthan=100kb&quot; might generate an expression of &quot;exclude=*.x or not largerthan=100kb and include=*.x&quot; or it might generate an expression of &quot;include=*.x and exclude=*.x&quot;</dd> 
<dt><b>randomrequired repo term...</b></dt> 
<dd>Configure the required content of a repository to a random expression.</dd> 
<dt><b>randomgroupwanted group term...</b></dt> 
<dd>Configure the groupwanted to a random expression.</dd> 
<dt><b>group repo group</b></dt> 
<dd>Add a repository to a group. This is equivilant to git-annex-group(1).</dd> 
<dt><b>ungroup repo group</b></dt> 
<dd>Remove a repository from a group. This is equivilant to git-annex-ungroup(1).</dd> 
<dt><b>metadata filename expression</b></dt> 
<dd>Change the metadata of the simulated file. The expression is in the same format as the --set option of the git-annex-metadata command. For example: <b>metadata foo year=2025</b></dd> 
<dt><b>maxsize repo size</b></dt> 
<dd>Configure the maximum size of a repository. This is equivilant to git-annex-maxsize(1).</dd> 
<dt><b>rebalance [on|off]</b></dt> 
<dd>Setting &quot;rebalance on&quot; is the equivilant of passing the --rebalance option to git-annex. Setting &quot;rebalance off&quot; undoes that.</dd> 
 
<dd>For example:</dd> 
 
<dd>maxsize foo 1tb <br/> rebalance on <br/> step 100 <br/> rebalance off</dd> 
<dt><b>clusternode name repo</b></dt> 
<dd>Simulate a repository being a node of a cluster, which can be referred to using the specified name.</dd> 
 
<dd>Rather than a cluster gateway being simulated as a separate entity, any connection to a cluster node with that name is treated as accessing that repository via the same cluster gateway.</dd> 
 
<dd>Since a cluster gateway knows about all changes that are made to nodes via it, every repository that has a connection to a cluster node will immediately know about changes that are made via that node, without needing a simulated git pull.</dd> 
 
<dd>To simulate a repository being a node of more than one cluster, or behind multiple gateways in the same cluster, use this command to give it multiple names.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>EXAMPLES</h2>
<p>git-annex includes a collection of sim files, at &lt;https://git-annex.branchable.com/sims/&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-test(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
