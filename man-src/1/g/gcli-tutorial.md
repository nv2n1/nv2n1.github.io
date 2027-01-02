---
title: "gcli-tutorial(1)"
name: "gcli-tutorial"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-tutorial/"
description: "Tutorial of GCLI – Generated Offline Version of https://herrhotzenplotz.de/gcli/tutorial"
---

<p>Tutorial of GCLI - Generated Offline Version of https://herrhotzenplotz.de/gcli/tutorial</p><h2>Installing GCLI</h2> <h3>Through package manager</h3>
<p>If you’re on FreeBSD you can just install gcli by running the following command:</p>

<pre># pkg install gcli
</pre>
<p>On NetBSD you can run:</p>

<pre># pkgin install gcli
</pre>
<p>On Ubuntu, Debian, Devuan and the like you can run:</p>

<pre># apt install gcli
</pre>
<p>On ArchLinux you can either use the AUR manually or use your favourite AUR helper:</p>

<pre># yay -S gcli
</pre> <h3>Compile the source code</h3>
<p>Other operating systems may currently require manual compilation and installation.</p> <h3>Windows NT Notes</h3>
<p>It is entirely possible to build gcli on Windows using <a href="https://msys2.org">MSYS2</a>. Please follow their instructions on how to set up a development environment.</p> <h3>Generic build instructions</h3>
<p>For this purpose go to <a href="https://herrhotzenplotz.de/gcli/releases">https://herrhotzenplotz.de/gcli/releases</a> and choose the latest release. Then download one of the tarballs.</p>
<p>For version 1.1.0 this would be:</p>
<p><a href="https://herrhotzenplotz.de/gcli/releases/gcli-1.1.0/gcli-1.1.0.tar.xz">https://herrhotzenplotz.de/gcli/releases/gcli-1.1.0/gcli-1.1.0.tar.xz</a></p>
<p>Now that you have a link, you can download it, extract it, compile the code and install it:</p>

<pre>$ mkdir ~/build
$ cd ~/build
$ curl -4LO https://herrhotzenplotz.de/gcli/releases/gcli-1.1.0/gcli-1.1.0.tar.xz
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100  342k  100  342k    0     0  2739k      0 --:--:-- --:--:-- --:--:-- 2736k
$ ls
gcli-1.1.0.tar.xz
$
</pre>
<p>Install the dependencies for building gcli:</p>
<p>e.g. on Debian systems:</p>

<pre># apt install libcurl4-openssl-dev pkgconf build-essential
</pre>
<p>or on MSYS2:</p>

<pre>$ pacman -S libcurl-devel pkgconf
</pre>
<p>Extract the tarball:</p>

<pre>$ tar xf gcli-1.1.0.tar.xz
$ cd gcli-1.1.0
</pre>
<p>Configure, build and install gcli:</p>

<pre>$ ./configure
...
$ make
...
$ make install
</pre>
<p>Check that the shell finds gcli:</p>

<pre>$ which gcli
/usr/local/bin/gcli
$
$ gcli version
gcli 1.1.0 (amd64-unknown-freebsd13.2)
Using libcurl/8.1.2 OpenSSL/1.1.1t zlib/1.2.13 libpsl/0.21.2 (+libidn2/2.3.4) libssh2/1.11.0 nghttp2/1.53.0
Using vendored pdjson library
Report bugs at https://gitlab.com/herrhotzenplotz/gcli/.
Copyright 2021, 2022, 2023 Nico Sonack &lt;nsonack@herrhotzenplotz.de&gt; and contributors.
$
</pre> <h3>Advanced Windows Environment Setup</h3>
<p>In case you want to use the installed gcli from outside MSYS2 (e.g. in cmd.exe) you may wish to update the Path environment variable and add the C:\msys2\usr\bin directory to it. Make sure you have the library paths set up correctly.</p> <h2>First steps</h2> <h3>Listing issues</h3>
<p>Let’s start off by listing some issues - here for the curl project which is hosted on GitHub under curl/curl. To list issues for it one would run:</p>

<pre>$ gcli -t github issues -o curl -r curl
</pre>
<p>You will see the list of the 30 most recent open issue tickets. The command above does the following:</p>
<ul> <li>invoke gcli  </li> <li>as a global option we switch it into GitHub-Mode  </li> <li>invoke the issues subcommand  </li> <li>operate on the repository owner curl (-o curl)  </li> <li>operate on the repository curl (-r curl)</li>
</ul>
<p>Note that the -t github option goes before the issues subcommand because it is a global option for gcli that affects how all the following things like subcommands operate.</p>
<p>However, now I also want to see closed issues:</p>

<pre>$ gcli -t github issues -o curl -r curl -a
</pre>
<p>The -a option will disregard the status of the issue.</p>
<p>Oh and the screen is a bit cluttered by all these tickets - let’s only fetch the first 10 issues:</p>

<pre>$ gcli -t github issues -o curl -r curl -n10
</pre>
<p>gcli also accepts a shorthand that combines the forge, owner and repository into a single argument — gh:curl/curl is equivalent to -t github -o curl -r curl:</p>

<pre>$ gcli issues gh:curl/curl -a -n10
</pre>
<p>The prefix sets the forge: gh: for GitHub, gl: for GitLab, cb: for Codeberg. It works with any subcommand. The examples in this tutorial continue to use the explicit flags for clarity.</p> <h3>Searching for issues</h3>
<p>Before reporting a bug or looking for solutions to a problem that you found in a program you may want to search for issues.</p>
<p>Let’s search for avast in curl/curl:</p>

<pre>$ gcli -t github issues -o curl -r curl -a avast
NUMBER  NOTES  STATE   TITLE
 11383      9  open    Issue with FileZilla server (GnuTLS) and close_notify
 10551      7  closed  Unable to use curl 7.87 for SSL connections on Windows 10 Pro
  8848      2  closed  CURL SSL certificate problem when AVAST HTTPS scanning enabled
$
</pre>
<p>As you can see searching for something is just a matter of appending keywords to the issues subcommand. You can specify any amount of search terms - they will all be used in the query. Again, -a ignores the status of the issue such that we also see closed tickets.</p> <h3>Examining issues</h3>
<p>As of now we only produced lists of issues. However, we may also want to look at the details of an issue such as:</p>
<ul> <li>the original post  </li> <li>labels  </li> <li>comments  </li> <li>assignees of the issue (that is someone who is working on the bug)</li>
</ul>
<p>Let’s get a good summary of issue #11268 in the curl project:</p>

<pre>$ gcli -t github issues -o curl -r curl -i 11268 all
</pre>
<p>As you can see most of the options are the same, however now we tell gcli with the -i 11268 option that we want to work with a single issue. Then we tell gcli what actions to perform on the issue. Another important action is comments. Guess what it does:</p>

<pre>$ gcli -t github issues -o curl -r curl -i 11268 comments
</pre>
<p>I know a person that likes to post long verbose traces. Let’s search for an issue authored by them on the OpenSSL GitHub page:</p>

<pre>$ gcli -t github issues -o openssl -r openssl -A blastwave -a
NUMBER  STATE   TITLE
 20379  open    test &quot;80-test_ssl_new.t&quot; fails on Solaris 10 SPARCv9
 10547  open    Strict C90 CFLAGS results in sha.h:91 ISO C90 does not support long long
  8048  closed  OPENSSL_strnlen SIGSEGV in o_str.c line 76
$
</pre>
<p>The -A option lets you filter for specific authors.</p>
<p>Let’s look at the issue state of #10547:</p>

<pre>$ gcli -t github issues -o openssl -r openssl -i 10547 status
     NAME : 10547
    TITLE : Strict C90 CFLAGS results in sha.h:91 ISO C90 does not support long long
  CREATED : 2019-12-01T04:35:23Z
   AUTHOR : blastwave
    STATE : open
 COMMENTS : 9
   LOCKED : no
   LABELS : triaged: bug
ASSIGNEES : none
$
</pre>
<p>That’s nine comments - let’s read the original post and the comments in our favourite pager less:</p>

<pre>$ gcli -t github issues -o openssl -r openssl -i 10547 op comments | less
</pre>
<p>As you can see gcli will accept multiple actions for an issue and executes them sequentially.</p> <h2>How to find documentation</h2>
<p>When using gcli one may not always remember all the options and flags for every subcommand. gcli has lots of integrated help to guide you through its commands.</p> <h3>Subcommand help</h3>
<p>You can list all available options for the issues subcommand by doing:</p>

<pre>$ gcli issues --help
</pre>
<p>With your current knowledge you can also explore the gcli pulls subcommand.</p> <h3>General usage</h3>
<p>Run the following command:</p>

<pre>$ gcli --help
usage: gcli [options] subcommand
OPTIONS:
  -a account     Use the configured account instead of inferring it
  -r remote      Infer account from the given git remote
  -t type        Force the account type:
                    - github (default: github.com)
                    - gitlab (default: gitlab.com)
                    - gitea (default: codeberg.org)
  -c             Force colour and text formatting.
  -q             Be quiet. (Not implemented yet)
  -v             Be verbose.
SUBCOMMANDS:
  ci             Github CI status info
  comment        Comment under issues and PRs
  config         Configure forges
  forks          Create, delete and list repository forks
  gists          Create, fetch and list Github Gists
  issues         Manage issues
  labels         Manage issue and PR labels
  milestones     Milestone handling
  pipelines      Gitlab CI management
  pulls          Create, view and manage PRs
  releases       Manage releases of repositories
  repos          Remote Repository management
  snippets       Fetch and list Gitlab snippets
  status         General user status and notifications
  api            Fetch plain JSON info from an API (for debugging purposes)
  version        Print version
gcli 1.2.0 (amd64-unknown-freebsd13.2)
Using libcurl/8.1.2 OpenSSL/1.1.1t zlib/1.2.13 libpsl/0.21.2 (+libidn2/2.3.4) libssh2/1.11.0 nghttp2/1.53.0
Using vendored pdjson library
Report bugs at https://gitlab.com/herrhotzenplotz/gcli/.
Copyright 2021, 2022, 2023 Nico Sonack &lt;nsonack@herrhotzenplotz.de&gt; and contributors.
</pre>
<p>This gives you an overview over all the available subcommands. Each subcommand in turn allows you to get its usage by supplying the --help option to it.</p> <h3>Manual pages</h3>
<p>Furthermore I recommend reading into the manual page gcli-issues(1) and gcli-pulls(1):</p>

<pre>$ man gcli-issues
$ man gcli-pulls
</pre> <h2>Setting up gcli for use with an account</h2>
<p>Creating issues on GitHub requires an account which we need to generate an authentication token for gcli.</p>
<p>If you want to test this with a different forge than GitHub look at the tutorial for other forges.</p>
<p>Log into your GitHub account and click on your account icon in the top right corner. Then choose the Settings option. Scroll down and choose Developer settings on the bottom of the left column. Under Personal access tokens choose Tokens (classic).</p>
<p>Click on Generate new token (classic).</p>
<p>Set a useful name such as gcli in the Note field, set the expiration to No expiration and allow the following Scopes:</p>
<ul> <li>repo  </li> <li>workflow  </li> <li>admin:public_key  </li> <li>gist</li>
</ul>
<p>Then create the token. It’ll be printed in green. Do not share it!</p>
<p>Now we need to tell gcli about this new token. To do this, create a configuration file for gcli - on Windows you need to do this from the MSYS2 Shell:</p>

<pre>$ mkdir -p ${HOME}/.config/gcli
$ vi ${HOME}/.config/gcli/config
</pre>
<p>Obviously, you can choose any other editor of your choice. Put the following into this file:</p>

<pre>defaults {
    editor=vi
    github-default-account=my-github-account
}
my-github-account {
    token=&lt;token-goes-here&gt;
    account=&lt;account-name&gt;
    forge-type=github
}
</pre>
<p>Replace the &lt;token-goes-here&gt; with the previously generated token and the &lt;account&gt; with your account name.</p>
<p>If you now run</p>

<pre>$ gcli -t github repos
</pre>
<p>you should get a list of your repos. If not, check again that you did all the steps above correctly.</p> <h2>Creating an issue</h2>
<p><b>Note</b>: This assumes you have configured gcli with an account for GitHub already.</p> <h3>Preparation</h3>
<p>For this case I have a playground repository that you may as well use for testing with gcli. It is available at herrhotzenplotz/ghcli-playground.</p>
<p>To see a list of issues, we can run:</p>

<pre>$ gcli -t github issues -o herrhotzenplotz -r ghcli-playground -a
NUMBER  NOTES  STATE   TITLE
    13      0  open    yet another issue
    12      0  closed  wat
    11      0  closed  blaaaaaaaaaaaaaaaaaaaah
    10      0  closed  &quot;this is the quoted&quot; issue title? anyone?&quot;
     9      0  closed  test
     8      0  closed  foobar
     7      0  closed  foobar
     5      0  closed  test2
     4      0  closed  test
$
</pre> <h3>Invoke gcli</h3>
<p>Let’s create a bug report where we complain about things not working:</p>

<pre>$ gcli -t github issues create -o herrhotzenplotz -r ghcli-playground \
    &quot;Bug: Doesn't work on my machine&quot;
</pre>
<p>The message “Bug: doesn’t work on my machine” is the title of the issue.</p> <h3>Original Post</h3>
<p>You will see the default editor come up and instruct you to type in a message. This message is the “original post” or the body of the issue ticket that you’re about to submit. You can use Markdown Syntax:</p>

<pre> I tried building this code on my machine but unfortunately it errors
 out with the following message:
 ```console
 $ make love
 make: don't know how to make love. Stop
 make: stopped in /tmp/wat
 $
 ```
 What am I doing wrong?
 ! ISSUE TITLE : Bug: Doesn't work on my machine
 ! Enter issue description above.
 ! All lines starting with '!' will be discarded.
</pre> <h3>Submit the issue</h3>
<p>After you save and exit the editor gcli gives you a chance to check back and finally submit the issue. Type ‘y’ and hit enter.</p>
<p>You can check back if the issue was created and also view details about it as you learned earlier.</p> <h2>Commenting</h2>
<p>Discussions on GitHub and the like are done through comments. You can comment on issues and pull requests.</p> <h3>Reviewing a discussion</h3>
<p>Say you were looking at an issue in curl/curl:</p>

<pre>$ gcli issues -o curl -r curl -i 11461 comments
</pre> <h3>Create the comment</h3>
<p>And now you wish to respond to this thread:</p>

<pre>$ gcli comment -o curl -r curl -i 11461
</pre>
<p>This will now open the editor and lets you type in your message. After saving and exiting gcli will ask you to confirm. Type ‘y’ and hit enter:</p>

<pre>$ gcli -t github comment -o curl -r curl -i 11461
You will be commenting the following in curl/curl #11461:
Is this okay? [yN] y
$
</pre> <h3>Commenting on pull requests</h3>
<p>When you want to comment under a pull request use the -p flag instead of the -i flag to indicate the PR number.</p> <h2>Creating a pull request</h2>
<p>Creating a pull request with gcli is usually as simple as running</p>

<pre>$ gcli pulls create
</pre> <h3>Preparation</h3>
<p>Suppose you have a git repository forked and cloned:</p>

<pre>$ git clone git@github.com:contour-terminal/contour
$ cd contour
$ gcli forks create --into herrhotzenplotz
</pre>
<p>Then you do some work on whatever feature you’re planning to submit:</p>

<pre>$ git checkout -b my-amazing-feature
&lt;hackhackhack&gt;
$ git add -p
$ git commit
</pre> <h3>Push your changes</h3>
<p>You then push your changes to your fork:</p>

<pre>$ git push origin my-amazing-feature
</pre> <h3>Create the pull request</h3>
<p>Now you can run the command to create the pull request:</p>

<pre>$ gcli pulls create
From (owner:branch) [herrhotzenplotz:my-amazing-feature]:
Owner [contour-terminal]:
Repository [contour]:
To Branch [master]:
Title: Add new amazing feature
Enable automerge? [yN]:
</pre>
<p>Most of the defaults you should be able to simply accept. This assumes that you have the source branch checked out locally and remotes are configured appropriately.</p>
<p>Otherwise you can just change the defaults by entering the correct values.</p> <h3>Enter original post</h3>
<p>After you entered all the meta data of the pull request gcli will drop you into your editor and lets you enter a message for the pull request.</p> <h3>Submit</h3>
<p>After you saved and exit type y and hit enter to submit the pull request.</p> <h2>Other forges and bugtrackers</h2>
<p>gcli is capable of not only interacting with Github. It also currently supports:</p>
<ul> <li>GitLab  </li> <li>Gitea  </li> <li>Bugzilla</li>
</ul> <h3>Bugzilla</h3> <h3>Notes</h3>
<p>Bugzilla is commonly used as a bug tracker in various large open-source projects such as FreeBSD, the Linux Kernel, Mozilla and Gentoo.</p> <h3>Searching</h3>
<p>Suppose you want to search for bug reports containing sparc in the Gentoo Bugzilla.</p>
<p>In this case you need to configure an account that points at the correct URL in $HOME/.config/gcli/config by adding:</p>

<pre>gentoo {
    forge-type=bugzilla
    api-base=https://bugs.gentoo.org/
}
</pre>
<p>Now you can search the Gentoo Bugs:</p>

<pre>$ gcli -a gentoo issues sparc
NUMBER  NOTES  STATE        TITLE
924443      0  UNCONFIRMED  Add keyword ~sparc for app-misc/fastfetch
924430      0  RESOLVED     media-libs/assimp-5.3.1 fails tests on sparc
924215      0  CONFIRMED    dev-libs/libbson dev-libs/mongo-c-driver: alpha arm ia64 mips ppc ppc64 s390 sparc keyword req
924191      0  CONFIRMED    media-libs/exempi: unaligned access causes dev-python/python-xmp-toolkit-2.0.2 to fails tests on sparc (test_file_to_dict (test.test_core_unit.UtilsTestCase.test_file_to_dict) ... Bus error)
924180      0  CONFIRMED    dev-python/psycopg-3.1.17[native-extensions] fails tests on sparc: tests/test_copy_async.py::test_read_rows[asyncio-names-1] Fatal Python error: Bus error
924031      0  IN_PROGRESS  sys-apps/bfs: ~arm ~arm64 ~ppc ~ppc64 ~sparc keywording
923968      0  CONFIRMED    dev-python/pyarrow-15.0.0 fails to configure on sparc: CMake Error at cmake_modules/SetupCxxFlags.cmake:42 (message): Unknown system processor
921245      0  CONFIRMED    media-video/rav1e-0.6.6 fails to compile on sparc: Assertion `DT.dominates(RHead, LHead) &amp;&amp; &quot;No dominance between recurrences used by one SCEV?&quot;' failed.
920956      0  CONFIRMED    dev-python/pygame-2.5.2: pygame.tests.font_test SIGBUS on sparc
920737      0  CONFIRMED    sparc64-solaris Prefix no longer supported
&lt;snip&gt;
</pre> <h3>Issue details</h3>
<p>Furthermore we can look at single issues:</p>

<pre>$ gcli -a gentoo issues -i 920737 all comments
   NUMBER : 920737
    TITLE : sparc64-solaris Prefix no longer supported
  CREATED : 2023-12-26T19:20:58Z
  PRODUCT : Gentoo Linux
COMPONENT : Profiles
   AUTHOR : Tom Williams
    STATE : CONFIRMED
   LABELS : none
ASSIGNEES : prefix
ORIGINAL POST
    Resurrecting a Prefix install on Solaris 11.4 SPARC. It was working rather well
    for me; after a hiatus I had hoped to use it again but my first emerge --sync
    has removed the profile needed to merge any updates or new packages.
    I note commit 8e006b67e06a19fae10c6059c7fc5ede88834601 in May 2023 removed the
    profile and keywording for prefixed installs.
    There is no associated comment. There doesn't seem to be a bug report in regards
    to the change (I'm quite sure almost nobody uses it, so probably fair enough)
    Any easy way to restore the profile for now? Eventually Solaris/SPARC and thus
    Prefix will be gone anyway, but useful for now.
    Thanks for your continued efforts.
AUTHOR : sam
DATE   : 2023-12-26T19:21:33Z
         I think at the very least, when removing Prefix support in future, a 'deprecated'
         file should be added to the relevant profiles asking if anyone is using
         it to step forward.
AUTHOR : grobian
DATE   : 2023-12-26T22:58:12Z
         Solaris 11.4 itself is a problem.  I doubt you ever had it &quot;working&quot;.
AUTHOR : grobian
DATE   : 2023-12-26T22:59:57Z
         Linux sparc team is not relevant here
$
</pre> <h3>GitLab</h3> <h3>Configuring an account for use with a token</h3>
<p>First you need to generate a token:</p>
<dl> 
<dt>1.</dt> 
<dd>Click on your avatar in the top left corner  </dd> 
<dt>2.</dt> 
<dd>Choose Preferences in the popup menu  </dd> 
<dt>3.</dt> 
<dd>Select Access tokens in the preference menu  </dd> 
<dt>4.</dt> 
<dd>Click the Add new token button  </dd> 
<dt>5.</dt> 
<dd>Choose some reasonable values  </dd>
</dl> <ul> <li>The token name can be your hostname e.g. gcli $(hostname)  </li> <li>Clear the expiration date. It will be defaulted to some high value by GitLab.  </li> <li>Select the api scope</li>
</ul> <p>Now click Create personal access token. Save this token - <b>do not share it with anyone else</b>.</p>
<p>You can now update your gcli config in $HOME/.config/gcli/config:</p>

<pre>defaults {
    gitlab-default-account=gitlab-com
    ...
}
gitlab-com {
    account=&lt;your-username-at-gitlab&gt;
    token=&lt;the-token-you-just-created&gt;
    forge-type=gitlab
}
</pre>
<p>After that you should be able to run the following command:</p>

<pre>$ gcli -t gitlab issues -o herrhotzenplotz -r gcli
</pre>
<p>Or more concisely using the forge path shorthand. Once your account is configured you can also use its name as the prefix directly, which is handy when you have multiple accounts of the same forge type:</p>

<pre>$ gcli issues gl:herrhotzenplotz/gcli
$ gcli issues gitlab-com:herrhotzenplotz/gcli
</pre>
<p>If this process errors out check the above steps. If you believe this is a bug, please report it at our issue tracker!</p> <h3>Gitea</h3>
<p>The steps here are roughly the same as with GitLab.</p>
<p>To generate a token:</p>
<dl> 
<dt>1.</dt> 
<dd>Click your avatar in the top-right corner  </dd> 
<dt>2.</dt> 
<dd>Choose Settings in the popup menu  </dd> 
<dt>3.</dt> 
<dd>Select Applications in the menu on the left  </dd> 
<dt>4.</dt> 
<dd>Under Generate new token enter a reasonable token name  </dd> 
<dt>5.</dt> 
<dd>Click the Generate token button  </dd> 
<dt>6.</dt> 
<dd>Save the token - <b>do not share it with anyone else</b>.</dd>
</dl>
<p>You can now update your gcli config file in $HOME/.config/gcli/config:</p>

<pre>defaults {
    gitea-default-account=codeberg-org
    ...
}
codeberg-org {
    account=&lt;your-username-at-gitea&gt;
    token=&lt;the-token-you-just-created&gt;
    forge-type=gitea
    api-base=https://codeberg.org/api/v1
}
</pre>
<p>The example here uses Codeberg. Update these fields as needed for your own use case.</p>
