---
title: "secsh(5)"
name: "secsh"
section: "5"
letter: "s"
url: "/docs/linux/man/5-secsh/"
description: "secsh – the Secure Shell protocol"
---

<p>secsh – the Secure Shell protocol</p> <h2>DESCRIPTION</h2>
<p><b>secsh</b> is a protocol suite for secure remote login and other secure network services over an insecure network. It is outlined in <b>[SECSH]</b>. It has three major components:</p>
<dl> 
<dt>The Transport layer protocol</dt> 
<dd>This protocol, specified in <b>[SECSH-TLP]</b>, provides server authentication, confidentiality, and integrity with perfect forward secrecy.</dd> 
<dt>The User authentication protocol</dt> 
<dd>This protocol, specified in <b>[SECSH-AUTH]</b>, is used to authenticate a client to a server.</dd> 
<dt>The Connection protocol</dt> 
<dd>This protocol, specified in <b>[SECSH-CONN]</b>, multiplexes an encrypted tunnel into several logical channels.</dd>
</dl> <h2>IMPLEMENTATIONS</h2>
<p>Several implementations of the secsh protocol suite exist.</p>
<p>The <b>SSH2</b> product of SSH Communications Security Ltd., Finland &lt;URL:http://www.ssh.fi&gt; was the first. The secsh protocol suite has benefited a lot from their experience with their older SSH1 product, which is still in widespread use; it implements an older protocol (<b>[SSH1]</b>).</p>
<p>The <b>lsh</b> suite of programs is a free implementation of the secsh protocol suite; it is distributed under the GNU General Public License.</p>
 <h2>REFERENCES</h2>
<p><b>[SECSH-ARCH]</b> T. Ylonen, T. Kivinen, M. Saarinen, T. Rinne and S. Lehtinen, <i>SSH Protocol Architecture</i>, Internet draft, 6 August 1998</p>
<p><b>[SECSH-TRANS]</b> T. Ylonen, T. Kivinen, M. Saarinen, T. Rinne and S. Lehtinen, <i>SSH Transport Layer Protocol</i>, Internet draft, 6 August 1998</p>
<p><b>[SECSH-AUTH]</b> T. Ylonen, T. Kivinen, M. Saarinen, T. Rinne and S. Lehtinen, <i>SSH Authentication Protocol</i>, Internet draft, 6 August 1998</p>
<p><b>[SECSH-CONN]</b> T. Ylonen, T. Kivinen, M. Saarinen, T. Rinne and S. Lehtinen <i>SSH Connection Protocol</i>, Internet draft, 6 August 1998</p>
<p><b>[SSH1]</b> T. Ylonen, <i>The SSH (Secure Shell) Remote Login Protocol</i>, Internet draft (expired), 15 November 1995</p> <h2>TRADEMARKS</h2>
<p>SSH and Secure Shell are trademarks or registered trademarks of SSH Communications Security Ltd.</p> <h2>AUTHOR</h2>
<p>This man-page was written by J.H.M. Dassen (Ray) &lt;jdassen@wi.LeidenUniv.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lsh</b>(1), <b>lshd</b>(8), <b>ssh2</b>(1), <b>sshd2</b>(8), <b>ssh1</b>(1), <b>sshd1</b>(8)</p>
