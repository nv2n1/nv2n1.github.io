---

title: "git-annex-shell(1)"
name: "git-annex-shell"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-shell/"
description: "git-annex-shell – Restricted login shell for git-annex only SSH access"
---

<p>git-annex-shell – Restricted login shell for git-annex only SSH access</p> <h2>SYNOPSIS</h2>
<pre><code>git-annex-shell [-c] command [params ...]</code></pre><h2>DESCRIPTION</h2>
<p>git-annex-shell is a restricted shell, similar to git-shell, which can be used as a login shell for SSH accounts.</p>
<p>Since its syntax is identical to git-shell's, it can be used as a drop-in replacement anywhere git-shell is used. For example it can be used as a user's restricted login shell.</p> <h2>COMMANDS</h2>
<p>Any command not listed below is passed through to git-shell.</p>
<p>Note that the directory parameter should be an absolute path, otherwise it is assumed to be relative to the user's home directory. Also the first &quot;/~/&quot; or &quot;/~user/&quot; is expanded to the specified home directory.</p>
<dl> 
<dt>configlist directory</dt> 
<dd>This outputs a subset of the git configuration, in the same form as <b>git config --list</b>. This is used to get the annex.uuid of the remote repository.</dd> 
 
<dd>When run in a repository that does not yet have an annex.uuid, one will be created, as long as a git-annex branch has already been pushed to the repository, or if the autoinit=1 flag is used to indicate initialization is desired.</dd> 
<dt>p2pstdio directory uuid</dt> 
<dd>This causes git-annex-shell to communicate using the git-annex p2p protocol over stdio.</dd> 
 
<dd>The uuid is the one belonging to the repository that will be communicating with git-annex-shell.</dd> 
<dt>notifychanges directory</dt> 
<dd>This is used by <b>git-annex remotedaemon</b> to be notified when refs in the remote repository are changed.</dd> 
<dt>gcryptsetup directory gcryptid</dt> 
<dd>Sets up a repository as a gcrypt repository.</dd> 
<dt>inannex directory [key ...]</dt> 
<dd>This checks if all specified keys are present in the annex, and exits zero if so.</dd> 
 
<dd>Exits 1 if the key is certainly not present in the annex. Exits 100 if it's unable to tell (perhaps the key is in the process of being removed from the annex).</dd> 
 
<dd>Used only by the gcrypt special remote.</dd> 
<dt>recvkey directory key</dt> 
<dd>This runs rsync in server mode to receive the content of a key, and stores the content in the annex.</dd> 
 
<dd>Used only by the gcrypt special remote.</dd> 
<dt>sendkey directory key</dt> 
<dd>This runs rsync in server mode to transfer out the content of a key.</dd> 
 
<dd>Used only by the gcrypt special remote.</dd> 
<dt>dropkey directory [key ...]</dt> 
<dd>This drops the annexed data for the specified keys.</dd> 
 
<dd>Used only by the gcrypt special remote.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--uuid=UUID</dt> 
 
 
<dd>git-annex uses this to specify the UUID of the repository it was expecting git-annex-shell to access. This is both a sanity check, and allows git-annex shell to proxy access to remotes, when configured by git-annex-update-proxy.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 
 
<dt>-- fields=val fields=val.. --</dt> 
<dd>Additional fields may be specified this way, to retain compatibility with past versions of git-annex-shell (that ignore these, but would choke on new dashed options).</dd> 
 
<dd>Currently used fields are autoinit= and remoteuuid=</dd>
</dl> <h2>HOOK</h2>
<p>After content is received or dropped from the repository by git-annex-shell, it runs a hook, <b>.git/hooks/annex-content</b> (or <b>hooks/annex-content</b> on a bare repository). The hook is not currently passed any information about what changed.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GIT_ANNEX_SHELL_READONLY</dt> 
 
 
<dd>If set, disallows any action that could modify the git-annex repository.</dd> 
 
<dd>Note that this does not prevent passing commands on to git-shell. For that, you also need ...</dd> 
<dt>GIT_ANNEX_SHELL_LIMITED</dt> 
<dd>If set, disallows running git-shell to handle unknown commands.</dd> 
<dt>GIT_ANNEX_SHELL_APPENDONLY</dt> 
<dd>If set, allows data to be written to the git-annex repository, but does not allow data to be removed from it.</dd> 
 
<dd>Note that this does not prevent passing commands on to git-shell, so you will have to separately configure git to reject pushes that overwrite branches or are otherwise not appends. The git pre-receive hook may be useful for accomplishing this.</dd> 
 
<dd>It's a good idea to enable annex.securehashesonly in a repository that's set up this way.</dd> 
<dt>GIT_ANNEX_SHELL_DIRECTORY</dt> 
<dd>If set, git-annex-shell will refuse to run commands that do not operate on the specified directory.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To make a <b>~/.ssh/authorized_keys</b> file that only allows git-annex-shell to be run, and not other commands, pass the original command to the -c option:</p>
<p> <br/> command=&quot;git-annex-shell -c \&quot;$SSH_ORIGINAL_COMMAND\&quot;&quot;,no-agent-forwarding,no-port-forwarding,no-X11-forwarding ssh-rsa AAAAB3NzaC1y[...] user@example.com</p>
<p>To further restrict git-annex-shell to a particular repository, and fully lock it down to read-only mode:</p>
<p> <br/> command=&quot;GIT_ANNEX_SHELL_DIRECTORY=/srv/annex GIT_ANNEX_SHELL_LIMITED=true GIT_ANNEX_SHELL_READONLY=true git-annex-shell -c \&quot;$SSH_ORIGINAL_COMMAND\&quot;&quot;,restrict ssh-rsa AAAAB3NzaC1y[...] user@example.com</p>
<p>Obviously, <b>ssh-rsa AAAAB3NzaC1y[...] user@example.com</b> needs to replaced with your SSH key. The above also assumes <b>git-annex-shell</b> is available in your <b>$PATH</b>, use an absolute path if it is not the case. Also note how the above uses the <b>restrict</b> option instead of an explicit list of functionality to disallow. This only works in certain OpenSSH releases, starting from 7.1p2.</p>
<p>To only allow adding new objects to the repository, the <b>GIT_ANNEX_SHELL_APPENDONLY</b> variable can be used as well:</p>
<p>command=&quot;GIT_ANNEX_SHELL_DIRECTORY=/srv/annex GIT_ANNEX_SHELL_APPENDONLY=true git-annex-shell -c \&quot;$SSH_ORIGINAL_COMMAND\&quot;&quot;,restrict ssh-rsa AAAAB3NzaC1y[...] user@example.com</p>
<p>This will not keep an attacker from destroying the git history, as explained above. For this you might want to disallow certain operations, like branch deletion and force-push, with options from <a href="/docs/linux/man/1-git-config/">git-config</a>(1). For example:</p>
<p>git config receive.denyDeletes true git config receive.denyNonFastForwards true</p>
<p>With this configuration, git commits can still remove files, but they will still be available in the git history and git-annex will retain their contents. Changes to <b>git-annex</b> branch, however, can negatively impact git-annex's location tracking information and might cause data loss. To work around this problem, more complex hooks are required, see for example the <b>update-paranoid</b> hook in the git source distribution.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p><a href="/docs/linux/man/1-git-shell/">git-shell</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
<p>&lt;http://git-annex.branchable.com/&gt;</p>
