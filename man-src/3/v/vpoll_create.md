---
title: "vpoll_create(3)"
name: "vpoll_create"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vpoll_create/"
description: "vpoll_create, vpoll_ctl, vpoll_close – generate synthetic events for poll/select/ppoll/pselect/epoll"
---

<p>vpoll_create, vpoll_ctl, vpoll_close – generate synthetic events for poll/select/ppoll/pselect/epoll</p> <h2>SYNOPSIS</h2>
<pre><code>#include *vpoll.h*
int vpoll_create(uint32_t init_events, int flags);
int vpoll_ctl(int fd, int op, uint32_t events);
int vpoll_close(int fd);</code></pre><h2>DESCRIPTION</h2>
<p>This library permits one to create a vpoll file descriptor “vpollfd” that can be used in poll/select/ppoll/pselect/epoll(2) system calls. The events reported by a can be controlled by vpoll_ctl. vpoll encodes the events using the same flags EPOLL* defined in <a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a>(2).</p>
<p>The library uses the vpoll extension for eventfd if the kernel provides it otherwise it (partially) emulates the feature using <a href="/docs/linux/man/2-socketpair/">socketpair</a>(2). The emulation supports only EPOLLIN, EPOLLOUT flags and a non standard version of EPOLLHUP/EPOLLRDHUP.</p>
<dl> 
<dt>vpoll_create</dt> 
<dd>This function creates a “vpollfd”. The argument <i>init_events</i> is used to set the initial state of events. The following value can be included in <i>flags</i>:</dd> 
 
<dd>FD_CLOEXEC: Set the close-on-exec flag on the new file descriptor. See the description of the O_CLOEXEC flag in <a href="/docs/linux/man/2-open/">open</a>(2) for reasons why this may be useful.</dd> 
<dt>vpoll_ctl</dt> 
<dd>This function changes the set of pending events reported by a “vpollfd”. The argument <i>op</i> can take the following values:</dd> 
 
<dd>VPOLL_CTL_ADDEVENTS: the events set in the argument <i>events</i> are added to the set of pending events.</dd> 
 
<dd>VPOLL_CTL_DELEVENTS: the events set in the argument <i>events</i> are deleted from the set of pending events.</dd> 
 
<dd>VPOLL_CTL_SETEVENTS: the value of the argument <i>events</i> is assigned to the set of pending events.</dd> 
<dt>vpoll_close</dt> 
<dd>This function closes the vpoll file descritor.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>vpoll_create returns the new file descriptor, or -1 if an error occurred (in which case, errno is set appropriately)</p>
<p>vpoll_ctl and vpoll_close return zero in case of success. On error, -1 is returned, and errno is set appropriately.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>#define _GNU_SOURCE
#include *stdio.h*
#include *stdlib.h*
#include *unistd.h*
#include *fcntl.h*
#include *errno.h*
#include *sys/epoll.h*
#include *vpoll.h*
int main(int argc, char *argv[]) {
  int vpollfd = vpoll_create(0, FD_CLOEXEC);
  int epfd = epoll_create1(EPOLL_CLOEXEC);
  struct epoll_event reqevents={EPOLLIN | EPOLLRDHUP | EPOLLERR |
      EPOLLOUT | EPOLLHUP | EPOLLPRI};
  epoll_ctl(epfd,  EPOLL_CTL_ADD, vpollfd, &amp;reqevents);
  switch (fork()) {
      case 0:
          sleep(3);
          vpoll_ctl(vpollfd, VPOLL_CTL_ADDEVENTS,  EPOLLIN);
          sleep(3);
          vpoll_ctl(vpollfd, VPOLL_CTL_ADDEVENTS,  EPOLLIN);
          sleep(3);
          vpoll_ctl(vpollfd, VPOLL_CTL_ADDEVENTS,  EPOLLOUT);
          sleep(3);
          vpoll_ctl(vpollfd, VPOLL_CTL_ADDEVENTS,  EPOLLHUP);
          sleep(3);
          exit(0);
      default:
          while (1) {
              struct epoll_event ev;
              int n = epoll_wait(epfd, &amp;ev, 1, 1000);
              if (n * 0) {
                  perror(&quot;epoll_wait&quot;);
                  break;
              }
              if (n * 0) {
                  printf(&quot;GOT event %x\n&quot;, ev.events);
                  vpoll_ctl(vpollfd, VPOLL_CTL_DELEVENTS, ev.events);
                  if (ev.events &amp; EPOLLHUP)
                          break;
              } else {
                  printf(&quot;timeout\n&quot;);
              }
          }
          break;
      case -1:
          printf(&quot;fork error\n&quot;);
  }
  vpoll_close(vpollfd);
  close(epfd);
  return 0;
}
    </pre> </dd>
</dl>
<p>On a machine running a Linux Kernel providing eventfd/vpoll the output of this program is:</p>
<dl> 
 
<dd> <pre>timeout
timeout
GOT event 1
timeout
timeout
GOT event 1
timeout
timeout
GOT event 4
timeout
timeout
GOT event 10
    </pre> </dd>
</dl>
<p>Instead when the demo program runs using the emulation layer the output is:</p>
<dl> 
 
<dd> <pre>timeout
timeout
GOT event 1
timeout
timeout
GOT event 1
timeout
timeout
GOT event 4
timeout
timeout
GOT event 2011
    </pre> </dd>
</dl>
<p>In fact, the emulator uses a socketpair to generate the events. Hangup is emulated by closing the other end of the socketpair: this generates EPOLLHUP as well as EPOLLIN and EPOLLRDHUP.</p> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli.</p>
