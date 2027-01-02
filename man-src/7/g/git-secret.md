---
title: "git-secret(7)"
name: "git-secret"
section: "7"
letter: "g"
url: "/docs/linux/man/7-git-secret/"
description: "git-secret – bash tool to store private data inside a git repo."
---

<p><b>git-secret</b> - bash tool to store private data inside a git repo.</p> <h2>Usage: Setting up git-secret in a repository</h2>
<p>These steps cover the basic process of using <b>git-secret</b> to specify users and files that will interact with <b>git-secret</b>, and to encrypt and decrypt secrets.</p>
<dl> 
<dt>1.</dt> 
<dd>Before starting, <i>make sure you have created a </i><b>gpg</b> RSA key-pair: which are a public key and a secret key pair, identified by your email address and stored with your gpg configuration. Generally this gpg configuration and keys will be stored somewhere in your home directory.</dd> 
<dt>2.</dt> 
<dd>Begin with an existing or new git repository.</dd> 
<dt>3.</dt> 
<dd>Initialize the <b>git-secret</b> repository by running <b>git secret init</b>. The <b>.gitsecret/</b> folder will be created, with subdirectories <b>keys/</b> and <b>paths/</b>, <b>.gitsecret/keys/random_seed</b> will be added to <b>.gitignore</b>, and <b>.gitignore</b> will be configured to <i>not</i> ignore <b>.secret</b> files.</dd> 
 

</dl>
<p><b>Note</b> all the contents of the <b>.gitsecret/</b> folder should be checked in, <b>/except/</b> the <b>random_seed</b> file. This also means that of all the files in <b>.gitsecret/</b>, only the <b>random_seed</b> file should be mentioned in your <b>.gitignore</b> file.</p>
<dl> 
<dt>1.</dt> 
<dd>Add the first user to the <b>git-secret</b> repo keyring by running <b>git secret tell your@email.id</b>.</dd> 
<dt>2.</dt> 
<dd>Now it´s time to add files you wish to encrypt inside the <b>git-secret</b> repository. This can be done by running <b>git secret add &lt;filenames...&gt;</b> command, which will also (as of 0.2.6) add entries to <b>.gitignore</b>, stopping those files from being be added or committed to the repo unencrypted.</dd> 
<dt>3.</dt> 
<dd>Then run <b>git secret hide</b> to encrypt the files you added with <b>git secret add</b>. The files will be encrypted with the public keys in your git-secret repo´s keyring, each corresponding to a user´s email that you used with <b>tell</b>.</dd> 
 

</dl>
<p>After using <b>git secret hide</b> to encrypt your data, it is safe to commit your changes. <b>NOTE:</b> It´s recommended to add the <b>git secret hide</b> command to your <b>pre-commit</b> hook, so you won´t miss any changes.</p>
<dl> 
<dt>1.</dt> 
<dd>Later you can decrypt files with the <b>git secret reveal</b> command, or print their contents to stdout with the <b>git secret cat</b> command. If you used a password on your GPG key (always recommended), it will ask you for your password. And you´re done!</dd> 
 

</dl> <h3>Usage: Adding someone to a repository using git-secret</h3>
<dl> 
<dt>1.</dt> 
<dd><i>Get their </i><b>gpg</b> public-key. <b>You won´t need their secret key.</b> They can export their public key for you using a command like:</dd> 
 

</dl>
<p><b>gpg --armor --export their@email.com &gt; public_key.txt</b> <b># armor here makes it ascii</b></p>
<dl> 
<dt>1.</dt> 
<dd>Import this key into your <b>gpg</b> keyring (in <b>~/.gnupg</b> or similar) by running <b>gpg --import public_key.txt</b></dd> 
<dt>2.</dt> 
<dd>Now add this person to your secrets repo by running <b>git secret tell their@email.id</b> (this will be the email address associated with their public key)</dd> 
<dt>3.</dt> 
<dd>Now remove the other user´s public key from your personal keyring with <b>gpg --delete-keys their@email.id</b></dd> 
<dt>4.</dt> 
<dd>The newly added user cannot yet read the encrypted files. Now, re-encrypt the files using <b>git secret reveal; git secret hide -d</b>, and then commit and push the newly encrypted files. (The -d options deletes the unencrypted file after re-encrypting it). Now the newly added user will be able to decrypt the files in the repo using <b>git-secret reveal</b>.</dd> 
 

</dl>
<p>Note that when you first add a user to a git-secret repo, they will not be able to decrypt existing files until another user re-encrypts the files with the new keyring.</p>
<p>If you do not want unexpected keys added, you can configure some server-side security policy with the <b>pre-receive</b> hook.</p> <h3>Using gpg</h3>
<p>You can follow a quick <b>gpg</b> tutorial at devdungeon <i>https://www.devdungeon.com/content/gpg-tutorial</i>. Here are the most useful commands to get started:</p>
<p>To generate a RSA key-pair, run:</p>
<dl> 
 
<dd> <pre>gpg --gen-key</pre> </dd> 
 

</dl>
<p>To export your public key, run:</p>
<dl> 
 
<dd> <pre>gpg --armor --export your.email@address.com &gt; public-key.gpg</pre> </dd> 
 

</dl>
<p>To import the public key of someone else (to share the secret with them for instance), run:</p>
<dl> 
 
<dd> <pre>gpg --import public-key.gpg</pre> </dd> 
 

</dl>
<p>To make sure you get the original public keys of the indicated persons, be sure to use a secure channel to transfer it, or use a service you trust, preferably one that uses encryption such as Keybase, to retrieve their public key. Otherwise you could grant the wrong person access to your secrets by mistake!</p> <h3>Using git-secret for Continuous Integration / Continuous Deployment (CI/CD)</h3>
<p>When using <b>git-secret</b> for CI/CD, you get the benefit that any deployment is necessarily done with the correct configuration, since it is collocated with the changes in your code.</p>
<p>One way of doing it is the following:</p>
<dl> 
<dt>1.</dt> 
<dd><i>create a gpg key</i> for your CI/CD environment. You can chose any name and email address you want: for instance <b>MyApp Example &lt;myapp@example.com&gt;</b> if your app is called MyApp and your CI/CD provider is Example. It is easier not to define a passphrase for that key. However, if defining a passphrase is unavoidable, use a unique passphrase for the private key.</dd> 
<dt>2.</dt> 
<dd>run <b>gpg --armor --export-secret-key myapp@example.com</b> to get your private key value</dd> 
<dt>3.</dt> 
<dd>Create an env var on your CI/CD server <b>GPG_PRIVATE_KEY</b> and assign it the private key value. If a passphrase has been setup for the private key, create another env var on the CI/CD server <b>GPG_PASSPHRASE</b> and assign it the passphrase of the private key.</dd> 
<dt>4.</dt> 
<dd>Then write your Continuous Deployment build script. For instance:</dd> 
 
 
 
<dd> <pre># As the first step: install git-secret,
# see: https://git-secret.io/installation
# Create private key file
echo &quot;$GPG_PRIVATE_KEY&quot; &gt; ./private_key.gpg
# Import private key and avoid the &quot;Inappropriate ioctl for device&quot; error
gpg --batch --yes --pinentry-mode loopback --import private_key.gpg
# Reveal secrets without user interaction and with passphrase. If no passphrase
# is created for the key, remove `-p $GPG_PASSPHRASE`
git secret reveal -p &quot;$GPG_PASSPHRASE&quot;
# carry on with your build script, secret files are available ...</pre> </dd> 
 

</dl>
<p>Note: your CI/CD might not allow you to create a multiline value. In that case, you can export it on one line with</p>
<dl> 
 
<dd> <pre>gpg --armor --export-secret-key myapp@example.com | tr ´\n´ ´,´</pre> </dd> 
 

</dl>
<p>You can then create your private key file with:</p>
<dl> 
 
<dd> <pre>echo &quot;$GPG_PRIVATE_KEY&quot; | tr ´,´ ´\n´ &gt; ./private_key.gpg</pre> </dd> 
 

</dl>
<p>Also note: the <b>gpg</b> version on the CI/CD server <b>MUST INTEROPERATE</b> with the one used locally. Otherwise, <b>gpg</b> decryption can fail, which leads to <b>git secret reveal</b> reporting <b>cannot find decrypted version of file</b> error. The best way to ensure this is to use the same version of gnupg on different systems.</p> <h2>Environment Variables and Configuration</h2>
<p>You can configure the version of <b>gpg</b> used, or the extension your encrypted files use, to suit your workflow better. To do so, just set the required variable to the value you need. This can be done in your shell environment file or with each <b>git-secret</b> command. See below, or the man page of <b>git-secret</b> for an explanation of the environment variables <b>git-secret</b> uses.</p>
<p>The settings available to be changed are:</p>
<ul> <li><b>$SECRETS_VERBOSE</b> - sets the verbose flag to on for all <b>git-secret</b> commands; is identical to using <b>-v</b> on each command that supports it.</li> <li><b>$SECRETS_GPG_COMMAND</b> - sets the <b>gpg</b> alternatives, defaults to <b>gpg</b>. It can be changed to <b>gpg</b>, <b>gpg2</b>, <b>pgp</b>, <b>/usr/local/gpg</b> or any other value. After doing so rerun the tests to be sure that it won´t break anything. Tested with <b>gpg</b> and <b>gpg2</b>.</li> <li><b>$SECRETS_GPG_ARMOR</b> - sets the <b>gpg</b> <b>--armor</b> mode <i>https://www.gnupg.org/gph/en/manual/r1290.html</i>. Can be set to <b>1</b> to store secrets file as text. By default is <b>0</b> and store files as binaries.</li> <li><b>$SECRETS_EXTENSION</b> - sets the secret files extension, defaults to <b>.secret</b>. It can be changed to any valid file extension.</li> <li><b>$SECRETS_DIR</b> - sets the directory where <b>git-secret</b> stores its files, defaults to <b>.gitsecret</b>. It can be changed to any valid directory name.</li> <li><b>$SECRETS_PINENTRY</b> - allows user to specify a setting for <b>gpg</b>´s <b>--pinentry</b> option. See <b>gpg</b> docs <i>https://github.com/gpg/pinentry</i> for details about gpg´s <b>--pinentry</b> option.</li>
</ul>
<dl> 
 

</dl> <h2>The &lt;code&gt;.gitsecret&lt;/code&gt; folder (can be overridden with &lt;code&gt;SECRETS_DIR&lt;/code&gt;)</h2>
<p>This folder contains information about the files encrypted by git-secret, and about which public/private key sets can access the encrypted data.</p>
<p>You can change the name of this directory using the SECRETS_DIR environment variable.</p>
<p>Use the various <b>git-secret</b> commands to manipulate the files in <b>.gitsecret</b>, you should not change the data in these files directly.</p>
<p>Exactly which files exist in the <b>.gitsecret</b> folder and what their contents are vary slightly across different versions of gpg. Also, some versions of gpg might not work well with keyrings created or modified with newer versions of gpg. Thus it is best to use git-secret with the same version of gpg being used by all users. This can be forced by installing matching versions of gpg and using <b>SECRETS_GPG_COMMAND</b> environment variable.</p>
<p>For example, there is an issue between <b>gpg</b> version 2.1.20 and later versions which can cause problems reading and writing keyring files between systems (this shows up in errors like ´gpg: skipped packet of type 12 in keybox´).</p>
<p>This is not the only issue it is possible to encounter sharing files between different versions of <b>gpg</b>. Generally you are most likely to encounter issues between <b>gpg</b> versions if you use <b>git-secret tell</b> or <b>git-secret removeperson</b> to modify your repo´s <b>git-secret</b> keyring using a newer version of <b>gpg</b>, and then try to operate on that keyring using an older version of <b>gpg</b>.</p>
<p>The <b>git-secret</b> internal data is separated into two directories:</p> <h3>&lt;code&gt;.gitsecret/paths&lt;/code&gt;</h3>
<p>This directory currently contains only the file <b>mapping.cfg</b>, which lists all the files your storing encrypted. In other words, the path mappings: what files are tracked to be hidden and revealed.</p>
<p>All the other internal data is stored in the directory:</p> <h3>&lt;code&gt;.gitsecret/keys&lt;/code&gt;</h3>
<p>This directory contains data used by <b>git-secret</b> and <b>gpg</b> to encrypt files to be accessed by the permitted users.</p>
<p>In particular, this directory contains a <b>gnupg keyring</b> with public keys for the emails used with <b>tell</b>.</p>
<p>This is the keyring used to encrypt files with <b>git-secret-hide</b>.</p>
<p><b>git-secret-reveal</b> and <b>git-secret-cat</b>, which decrypt secrets, instead use the user´s <i>private keys</i> (which probably reside somewhere like ~/.gnupg/). Note that user´s private keys, needed for decryption, are <i>not</i> in the <b>.gitsecret/keys</b> directory.</p>
<p>Generally speaking, all the files in this directory <i>except</i> <b>random_seed</b> should be checked into your repo. By default, <b>git secret init</b> will add the file <b>.gitsecret/keys/random_seed</b> to your <b>.gitignore</b> file.</p>
<p>Again, you can change the name of this directory using the SECRETS_DIR environment variable.</p>
