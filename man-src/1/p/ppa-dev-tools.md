---
title: "ppa-dev-tools(1)"
name: "ppa-dev-tools"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppa-dev-tools/"
description: "ppa – interact with Launchpad's Personal Package Archive (PPA) service"
---

<p>ppa – interact with Launchpad's Personal Package Archive (PPA) service</p> <h2>SYNOPSIS</h2>
<pre><code>ppa [-h | --help] [-A | --credentials &lt;credentials_filename&gt;] [-C | --config &lt;config_filename&gt;] [-D | --debug] [-V | --version] [--dry-run] [-q | --quiet] [-v | --verbose] &lt;command&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Ppa-dev-tools is a collection of commands for interacting with <i>Launchpad</i>'s Personal Package Archive (PPA) service. Each of the commands is intended to be useful and usable independently on any PPA regardless of usage style or configuration.</p>
<p>One set of commands focus on providing command line alternatives to functionality provided by the <i>Launchpad</i> website. This includes creation, deletion, listing, and configuration of PPAs, and querying various properties about them.</p>
<p>The &quot;ppa wait&quot; command provides a functionality <b>not</b> available from the website: Polling and blocking until the PPA build system has finished and published uploaded packages.</p>
<p>A third capability is running <b>autopkgtest</b>(1) on one or more packages in the PPA, and then checking the results.</p>
<p><i>ppa-dev-tools</i> does not impose a workflow, but rather provides building blocks for users to craft their own workflows particular to their own use cases.</p> <h2>OPTIONS</h2>
<p>The following options are common to all ppa sub-commands.</p>
<p>-h, --help</p>
<p>Prints the synopsis and a list of the most commonly used commands.</p>
<p>-A, --credentials &lt;credentials_filename&gt;</p>
<p>Location of oauth credentials file. This permits managing Launchpad access without needing to log in via the web browser, which can be helpful in automation or if <b>ppa-dev-tools</b> is used on a host that lacks the ability to run a web browser due to graphical or other limitations. See <b>ppa credentials</b>(1) for details on how to create this file, and alternative ways of managing it.</p>
<p>-C, --config &lt;config_filename&gt;</p>
<p>Location of the ppa-dev-tools config file. This is optional, but can be used to change defaults or to specify values that should always be used when running its commands, such as credentials. See <b>FILES</b> (below) for details on the file and a few parameters that may be useful to set in it.</p>
<p>-D, --debug</p>
<p>Turn on general debugging. This is intended more for development purposes than to discover usage problems. Output may vary significantly from release to release.</p>
<p>-V, --version</p>
<p>Version information.</p>
<p>--dry-run</p>
<p>Simulate command without modifying anything. Be aware not all commands support this yet.</p>
<p>-q, --quiet</p>
<p>Minimize output during processing.</p>
<p>-v, --verbose</p>
<p>Makes ppa verbose. Useful for debugging usage problems and seeing what underlying commands are run.</p> <h2>PPA DEV TOOLS COMMANDS</h2>
<p><b>ppa-create</b>(1)</p>
<p>Registers a new PPA in Launchpad. Most of the settings that are configurable from the Launchpad website can be specified as arguments to this command, with the intent to make it straightforward to create and customize PPAs with a single command line. These configured parameters can later be changed via the website or the <b>ppa set</b> command (below) as desired.</p><p>The command will then display some information on using the PPA. This information display can be suppressed via the <b>--quiet</b> argument.</p> <p><b>ppa-credentials</b>(1)</p>
<p>Credentials can be created using the <b>ppa credentials create</b> command. This command will open a browser to an authorization page. Upon completion, the credentials will be written to the file credentials.oauth by default. This credentials file can then be used with other commands.</p>
<p><b>ppa-desc</b>(1)</p>
<p>Sets the PPA's publicly visible description text. This is effectively the same as <b>ppa set --description &lt;text&gt;</b>, however it also will accept description text from STDIN, which permits usage such as for example:</p><p>apt-cache show figlet | grep -E &quot;^Package|^Description-en|^ &quot; | ppa desc my-figlet-ppa</p> <p><b>ppa-destroy</b>(1)</p>
<p>Deletes the given PPA from Launchpad. This removes the record from Launchpad as well as all source and binary packages contained in it. Typically, the PPA's name will remain unavailable for some minutes or (sometimes) hours until Launchpad has completed processing things, but once it has, a fresh new PPA can be created with the same name.</p>
<p><b>ppa-list</b>(1)</p>
<p>Lists the canonical addresses of PPAs belonging to user.</p>
<p><b>ppa-show</b>(1)</p>
<p>Displays config info about a PPA. The information includes a link to the PPA, its sources and binaries, and the total number of downloads.</p>
<p><b>ppa-tests</b>(1)</p>
<p>Provides clickable links (or URLs) for triggering DEP8 autopkgtest runs for package(s) in the PPA. Also shows currently in-process tests, and summarizes the results once they've completed.</p><p>Note that running autopkgtests is restricted to those with package upload capabilities, so those without will need to print the URLs (via the --show-urls argument), and then request a core dev or other uploader to trigger them.</p> <h2>EXIT STATUS</h2>
<p><i>ppa</i> exits with status 0 if a command completes successfully, and nonzero on errors.</p> <h2>FILES</h2>
<p><i>~/.config/ppa-dev-tools/config.yml</i></p>

<p>Many of the command line options can be listed in this optional config file to make them apply globally as default values. These settings can still be overridden via the command line options.</p><p>Some specific settings that may prove handy in certain cases:</p>
<p><b>architectures</b>=<i>&lt;arch,...&gt;</i></p>
<p>Several commands assume the user will wish to operate on all available architectures if not otherwise specified. Specifying this setting in the config file will override this default behavior with a given comma-delimited list of desired architectures. This can be useful to avoid provisioning new PPAs to include problematic or low performance architectures, for example.</p>
<p><b>owner_name</b>=<i>&lt;lp-username&gt;</i></p>
<p>When a PPA is given by name rather than address, e.g. &quot;my-ppa&quot; instead of &quot;ppa:me/my-ppa&quot;, the owner name will be inferred from the currently logged-in Launchpad user. Setting this value in the config file will override that, which may be useful if the tools will be used without a Launchpad login. Another use case is if the user typically works with PPAs belonging to one of their teams, rather than to their own user.</p>
<p><b>pocket</b>=<i>&lt;release|security|updates|proposed|backports&gt;</i></p>
<p>This configuration value corresponds to the --pocket argument, allowing the default for the 'Ubuntu dependencies' form to be changed. By default new PPAs are set to &quot;updates&quot; as the default, which excludes the -proposed and -backports pocket. By specifying it in the config file rather than on the commandline it makes this the default for all <b>ppa</b> commands; notably including both <b>ppa create</b> and <b>ppa set</b>, the latter of which may be undesirable, so it is recommended to specify this as a command-specific configuration setting (see below).</p><p>See the --pocket options' documentation in <b>ppa create</b> for more details about the values.</p> <p><b>show_urls</b>=<i>&lt;true|false&gt;</i></p>
<p>By default, the <b>ppa tests</b>(1) command will display triggers as clickable hyperlinks in the terminal window. Not all terminal windows support ANSI links, and some users may just prefer seeing the full URLs. Setting this parameter in the config file will override that default and result in the URLs always being displayed.</p>
<p><b>wait_seconds</b>=<i>&lt;N&gt;</i></p>
<p>The time between polling by the <b>ppa wait</b>(1) command can be changed from its default value of 10 seconds, to customize the granularity or to minimize the load on the Launchpad service.</p> <h2>Command-specific Configuration</h2>
<p>Some commands share the same arguments, most notably <b>ppa create</b>(1) and <b>ppa set</b>(1), however one may wish certain custom values to apply by for calls to the former but not the latter. To differentiate this, in the &quot;config.yml&quot; use the YAML dict-in-dict style notation. For example:</p>
<p>### config.yaml ### credentials: ~/.config/ppa-dev-tools/credentials.oauth</p><p>create: <br/> architectures: amd64,ppc64el,s390x <br/> pocket: proposed</p>
<p>tests: <br/> show_urls: True</p>
<p>wait: <br/> wait_seconds: 60</p>  <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/ppa-dev-tools">https://bugs.launchpad.net/ppa-dev-tools</a> .</p> <h2>AUTHORS</h2>
<p><i>ppa-dev-tools</i> was originally created by Bryce Harrington for supporting X.org maintenance work on Canonical's Desktop Team, and later revised and significantly expanded as part of Canonical's Server Team to support Ubuntu distro maintenance more generally. Numerous contributions have been made by other Canonical engineers and Ubuntu community members. See the AUTHORS for their credits.</p> <h2>SEE ALSO</h2>
<p><b>git-ubuntu</b>(1)</p> <h2>PPA</h2>
<p>Part of the <b>ppa-dev-tools</b>(1) suite.</p>
