---
title: "tapset::syscalls(3)"
name: "tapset-syscalls"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-syscalls/"
description: "tapset::syscalls – systemtap syscall tapset"
---

<p>tapset::syscalls – systemtap syscall tapset</p>
 <h2>DESCRIPTION</h2>
<p>Following is an overview of available syscall probes and convenience variables they offer. By default, each syscall probe has name and argstr convenience variables, which are not included in the overview in order to keep it short. Non dwarf-based nd_syscall probes are supposed to have the same convenience variables.</p>
<dl> 
<dt><b>syscall.accept</b></dt> 
<dd>addr_uaddr, addrlen_uaddr, sockfd</dd> 
<dt><b>syscall.accept4</b></dt> 
<dd>addr_uaddr, addrlen_uaddr, flags, flags_str, sockfd</dd> 
<dt><b>syscall.access</b></dt> 
<dd>mode, mode_str, pathname, pathname_unquoted</dd> 
<dt><b>syscall.acct</b></dt> 
<dd>filename, filename_unquoted</dd> 
<dt><b>syscall.add_key</b></dt> 
<dd>description_uaddr, payload_uaddr, plen, ringid, type_uaddr</dd> 
<dt><b>syscall.adjtimex</b></dt> 
<dd>buf_str, buf_uaddr</dd> 
<dt><b>syscall.alarm</b></dt> 
<dd>seconds</dd> 
<dt><b>syscall.arch_prctl</b></dt> 
<dd>addr, code, code_str</dd> 
<dt><b>syscall.bind</b></dt> 
<dd>addrlen, my_addr_uaddr, sockfd, uaddr_af, uaddr_ip, uaddr_ip_port, uaddr_ipv6_flowinfo, uaddr_ipv6_scope_id</dd> 
<dt><b>syscall.bpf</b></dt> 
<dd>attr_uaddr, cmd, cmd_str, size</dd> 
<dt><b>syscall.brk</b></dt> 
<dd>brk</dd> 
<dt><b>syscall.capget</b></dt> 
<dd>data_uaddr, header_uaddr</dd> 
<dt><b>syscall.capset</b></dt> 
<dd>data_uaddr, header_uaddr</dd> 
<dt><b>syscall.chdir</b></dt> 
<dd>path, path_unquoted</dd> 
<dt><b>syscall.chmod</b></dt> 
<dd>mode, path, path_unquoted</dd> 
<dt><b>syscall.chown</b></dt> 
<dd>group, owner, path, path_unquoted</dd> 
<dt><b>syscall.chown16</b></dt> 
<dd>group, owner, path, path_unquoted</dd> 
<dt><b>syscall.chroot</b></dt> 
<dd>path, path_unquoted</dd> 
<dt><b>syscall.clock_adjtime</b></dt> 
<dd>clk_id, clk_id_str, tx_uaddr, tx_uaddr_str</dd> 
<dt><b>syscall.clock_getres</b></dt> 
<dd>clk_id, clk_id_str, res_uaddr</dd> 
<dt><b>syscall.clock_gettime</b></dt> 
<dd>clk_id, clk_id_str, tp_uaddr</dd> 
<dt><b>syscall.clock_nanosleep</b></dt> 
<dd>clk_id, clk_id_str, flags, flags_str, rem_uaddr, req_str, req_uaddr</dd> 
<dt><b>syscall.clock_settime</b></dt> 
<dd>clk_id, clk_id_str, tp_uaddr, tp_uaddr_str</dd> 
<dt><b>syscall.close</b></dt> 
<dd>fd</dd> 
<dt><b>syscall.compat_execve</b></dt> 
<dd>args, env_str, filename</dd> 
<dt><b>syscall.compat_execveat</b></dt> 
<dd>args, dirfd, dirfd_str, env_str, filename, flags, flags_str</dd> 
<dt><b>syscall.compat_getitimer</b></dt> 
<dd>value_uaddr, which</dd> 
<dt><b>syscall.compat_select</b></dt> 
<dd>exceptfds_uaddr, n, readfds_uaddr, timeout_str, timeout_uaddr, writefds_uaddr</dd> 
<dt><b>syscall.compat_setitimer</b></dt> 
<dd>ovalue_uaddr, value_str, value_uaddr, which, which_str</dd> 
<dt><b>syscall.compat_signalfd</b></dt> 
<dd>flags</dd> 
<dt><b>syscall.compat_sys_msgctl</b></dt> 
<dd>buf_uaddr, cmd, cmd_str, msqid</dd> 
<dt><b>syscall.compat_sys_msgrcv</b></dt> 
<dd>msgflg, msgflg_str, msgp_uaddr, msgsz, msgtyp, msqid</dd> 
<dt><b>syscall.compat_sys_msgsnd</b></dt> 
<dd>msgflg, msgflg_str, msgp_uaddr, msgsz, msqid</dd> 
<dt><b>syscall.compat_sys_recvmsg</b></dt> 
<dd>flags, flags_str, msg_uaddr, s</dd> 
<dt><b>syscall.compat_sys_semctl</b></dt> 
<dd>arg, cmd, cmdstr, semid, semnum</dd> 
<dt><b>syscall.compat_sys_semtimedop</b></dt> 
<dd>nsops, semid, sops_uaddr, timeout_str, timeout_uaddr</dd> 
<dt><b>syscall.compat_sys_sendmsg</b></dt> 
<dd>flags, flags_str, msg_uaddr, s</dd> 
<dt><b>syscall.compat_sys_shmat</b></dt> 
<dd>shmaddr_uaddr, shmflg, shmflg_str, shmid</dd> 
<dt><b>syscall.compat_sys_shmctl</b></dt> 
<dd>buf_uaddr, cmd, cmd_str, shmid</dd> 
<dt><b>syscall.connect</b></dt> 
<dd>addrlen, serv_addr_uaddr, sockfd, uaddr_af, uaddr_ip, uaddr_ip_port, uaddr_ipv6_flowinfo, uaddr_ipv6_scope_id</dd> 
<dt><b>syscall.copy_file_range</b></dt> 
<dd>fd_in, fd_out, flags, len, off_in, off_out</dd> 
<dt><b>syscall.creat</b></dt> 
<dd>mode, pathname, pathname_unquoted</dd> 
<dt><b>syscall.delete_module</b></dt> 
<dd>flags, flags_str, name_user, name_user_unquoted</dd> 
<dt><b>syscall.dup</b></dt> 
<dd>oldfd</dd> 
<dt><b>syscall.dup2</b></dt> 
<dd>flags, flags_str, newfd, oldfd</dd> 
<dt><b>syscall.dup3</b></dt> 
<dd>flags, flags_str, newfd, oldfd</dd> 
<dt><b>syscall.epoll_create</b></dt> 
<dd>flags, size</dd> 
<dt><b>syscall.epoll_ctl</b></dt> 
<dd>epfd, event_uaddr, fd, op, op_str</dd> 
<dt><b>syscall.epoll_pwait</b></dt> 
<dd>epfd, events_uaddr, maxevents, sigmask_uaddr, sigsetsize, timeout</dd> 
<dt><b>syscall.epoll_wait</b></dt> 
<dd>epfd, events_uaddr, maxevents, timeout</dd> 
<dt><b>syscall.eventfd</b></dt> 
<dd>count, flags, flags_str</dd> 
<dt><b>syscall.execve</b></dt> 
<dd>args, env_str, filename</dd> 
<dt><b>syscall.execveat</b></dt> 
<dd>args, dirfd, dirfd_str, env_str, filename, flags, flags_str</dd> 
<dt><b>syscall.exit</b></dt> 
<dd>status</dd> 
<dt><b>syscall.exit_group</b></dt> 
<dd>status</dd> 
<dt><b>syscall.faccessat</b></dt> 
<dd>dirfd, dirfd_str, mode, mode_str, pathname, pathname_unquoted</dd> 
<dt><b>syscall.faccessat2</b></dt> 
<dd>dirfd, dirfd_str, flags, flags_str, mode, mode_str, pathname, pathname_unquoted</dd> 
<dt><b>syscall.fadvise64</b></dt> 
<dd>advice, advice_str, fd, len, offset</dd> 
<dt><b>syscall.fallocate</b></dt> 
<dd>fd, len, mode, mode_str, offset</dd> 
<dt><b>syscall.fanotify_init</b></dt> 
<dd>event_f_flags, event_f_flags_str, flags, flags_str</dd> 
<dt><b>syscall.fanotify_mark</b></dt> 
<dd>dirfd, dirfd_str, fanotify_fd, flags, flags_str, mask, mask_str, pathname, pathname_unquoted</dd> 
<dt><b>syscall.fchdir</b></dt> 
<dd>fd</dd> 
<dt><b>syscall.fchmod</b></dt> 
<dd>fildes, mode</dd> 
<dt><b>syscall.fchmodat</b></dt> 
<dd>dirfd, dirfd_str, mode, pathname, pathname_unquoted</dd> 
<dt><b>syscall.fchown</b></dt> 
<dd>fd, group, owner</dd> 
<dt><b>syscall.fchown16</b></dt> 
<dd>fd, group, owner</dd> 
<dt><b>syscall.fchownat</b></dt> 
<dd>dirfd, dirfd_str, flags, flags_str, group, owner, pathname, pathname_unquoted</dd> 
<dt><b>syscall.fcntl</b></dt> 
<dd>arg, cmd, cmd_str, fd</dd> 
<dt><b>syscall.fdatasync</b></dt> 
<dd>fd</dd> 
<dt><b>syscall.fgetxattr</b></dt> 
<dd>filedes, name_str, name_str_unquoted, size, value_uaddr</dd> 
<dt><b>syscall.finit_module</b></dt> 
<dd>fd, flags, flags_str, uargs, uargs_unquoted</dd> 
<dt><b>syscall.flistxattr</b></dt> 
<dd>filedes, list_uaddr, size</dd> 
<dt><b>syscall.flock</b></dt> 
<dd>fd, operation</dd> 
<dt><b>syscall.fork</b></dt> 
 
<dt><b>syscall.fremovexattr</b></dt> 
<dd>filedes, name_str, name_str_unquoted, name_uaddr</dd> 
<dt><b>syscall.fsetxattr</b></dt> 
<dd>filedes, flags, flags_str, name_str, name_str_unquoted, name_uaddr, size, value_str, value_uaddr</dd> 
<dt><b>syscall.fstat</b></dt> 
<dd>buf_uaddr, filedes</dd> 
<dt><b>syscall.fstatat</b></dt> 
<dd>buf_uaddr, dirfd, dirfd_str, flags, flags_str, path, path_unquoted</dd> 
<dt><b>syscall.fstatfs</b></dt> 
<dd>buf_uaddr, fd</dd> 
<dt><b>syscall.fstatfs64</b></dt> 
<dd>buf_uaddr, fd, sz</dd> 
<dt><b>syscall.fsync</b></dt> 
<dd>fd</dd> 
<dt><b>syscall.ftruncate</b></dt> 
<dd>fd, length</dd> 
<dt><b>syscall.futex</b></dt> 
<dd>futex_uaddr, op, uaddr2_uaddr, utime_uaddr, val3, val</dd> 
<dt><b>syscall.futimesat</b></dt> 
<dd>dirfd, dirfd_str, filename, filename_uaddr, filename_unquoted, tvp_str, tvp_uaddr</dd> 
<dt><b>syscall.get_mempolicy</b></dt> 
<dd>addr, flags, flags_str, maxnode, nmask_uaddr, policy_uaddr</dd> 
<dt><b>syscall.get_robust_list</b></dt> 
<dd>len_uaddr, list_head_uaddr, pid</dd> 
<dt><b>syscall.get_thread_area</b></dt> 
<dd>u_info_str, u_info_uaddr</dd> 
<dt><b>syscall.getcpu</b></dt> 
<dd>cpu_uaddr, node_uaddr, tcache_uaddr</dd> 
<dt><b>syscall.getcwd</b></dt> 
<dd>buf_uaddr, size</dd> 
<dt><b>syscall.getdents</b></dt> 
<dd>count, dirp_uaddr, fd</dd> 
<dt><b>syscall.getegid</b></dt> 
 
<dt><b>syscall.geteuid</b></dt> 
 
<dt><b>syscall.getgid</b></dt> 
 
<dt><b>syscall.getgroups</b></dt> 
<dd>list_uaddr, size</dd> 
<dt><b>syscall.getitimer</b></dt> 
<dd>value_uaddr, which</dd> 
<dt><b>syscall.getpeername</b></dt> 
<dd>name_uaddr, namelen_uaddr, s</dd> 
<dt><b>syscall.getpgid</b></dt> 
<dd>pid</dd> 
<dt><b>syscall.getpgrp</b></dt> 
 
<dt><b>syscall.getpid</b></dt> 
 
<dt><b>syscall.getppid</b></dt> 
 
<dt><b>syscall.getpriority</b></dt> 
<dd>which, who</dd> 
<dt><b>syscall.getrandom</b></dt> 
<dd>buf, buf_unquoted, count, flags, flags_str</dd> 
<dt><b>syscall.getresgid</b></dt> 
<dd>egid_uaddr, rgid_uaddr, sgid_uaddr</dd> 
<dt><b>syscall.getresuid</b></dt> 
<dd>euid_uaddr, ruid_uaddr, suid_uaddr</dd> 
<dt><b>syscall.getrlimit</b></dt> 
<dd>resource, rlim_uaddr</dd> 
<dt><b>syscall.getrusage</b></dt> 
<dd>usage_uaddr, who, who_str</dd> 
<dt><b>syscall.getsid</b></dt> 
<dd>pid</dd> 
<dt><b>syscall.getsockname</b></dt> 
<dd>name_uaddr, namelen_uaddr, s</dd> 
<dt><b>syscall.getsockopt</b></dt> 
<dd>fd, level, level_str, optlen_uaddr, optname, optname_str, optval_uaddr</dd> 
<dt><b>syscall.gettid</b></dt> 
 
<dt><b>syscall.gettimeofday</b></dt> 
<dd>tv_uaddr, tz_uaddr</dd> 
<dt><b>syscall.getuid</b></dt> 
 
<dt><b>syscall.getxattr</b></dt> 
<dd>name_str, name_str_unquoted, path, path_unquoted, size, value_uaddr</dd> 
<dt><b>syscall.init_module</b></dt> 
<dd>len, uargs, uargs_unquoted, umod_uaddr</dd> 
<dt><b>syscall.inotify_add_watch</b></dt> 
<dd>fd, mask, mask_str, path, path_uaddr, path_unquoted</dd> 
<dt><b>syscall.inotify_init</b></dt> 
<dd>flags</dd> 
<dt><b>syscall.inotify_rm_watch</b></dt> 
<dd>fd, wd</dd> 
<dt><b>syscall.io_cancel</b></dt> 
<dd>ctx_id, iocb_uaddr, result_uaddr</dd> 
<dt><b>syscall.io_destroy</b></dt> 
<dd>ctx</dd> 
<dt><b>syscall.io_getevents</b></dt> 
<dd>ctx_id, events_uaddr, min_nr, nr, timeout_uaddr, timestr</dd> 
<dt><b>syscall.io_setup</b></dt> 
<dd>ctxp_uaddr, maxevents</dd> 
<dt><b>syscall.io_submit</b></dt> 
<dd>ctx_id, iocbpp_uaddr, nr</dd> 
<dt><b>syscall.ioctl</b></dt> 
<dd>argp, fd, request</dd> 
<dt><b>syscall.ioperm</b></dt> 
<dd>from, num, turn_on</dd> 
<dt><b>syscall.iopl</b></dt> 
<dd>level</dd> 
<dt><b>syscall.ioprio_get</b></dt> 
<dd>which, which_str, who</dd> 
<dt><b>syscall.ioprio_set</b></dt> 
<dd>ioprio, ioprio_str, which, which_str, who</dd> 
<dt><b>syscall.kcmp</b></dt> 
<dd>idx1, idx2, pid1, pid2, type, type_str</dd> 
<dt><b>syscall.kexec_file_load</b></dt> 
<dd>cmdline, cmdline_len, cmdline_unquoted, flags, flags_str, initrd_fd, kernel_fd</dd> 
<dt><b>syscall.kexec_load</b></dt> 
<dd>entry, flags, flags_str, nr_segments, segments_uaddr</dd> 
<dt><b>syscall.keyctl</b></dt> 
<dd>arg2, arg3, arg4, arg5, option</dd> 
<dt><b>syscall.kill</b></dt> 
<dd>pid, sig, sig_name</dd> 
<dt><b>syscall.lchown</b></dt> 
<dd>group, owner, path, path_unquoted</dd> 
<dt><b>syscall.lchown16</b></dt> 
<dd>group, owner, path, path_unquoted</dd> 
<dt><b>syscall.lgetxattr</b></dt> 
<dd>name_str, name_str_unquoted, path, path_unquoted, size, value_uaddr</dd> 
<dt><b>syscall.link</b></dt> 
<dd>newpath, newpath_unquoted, oldpath, oldpath_unquoted</dd> 
<dt><b>syscall.linkat</b></dt> 
<dd>flags, flags_str, newdirfd, newdirfd_str, newpath, newpath_unquoted, olddirfd, olddirfd_str, oldpath, oldpath_unquoted</dd> 
<dt><b>syscall.listen</b></dt> 
<dd>backlog, sockfd</dd> 
<dt><b>syscall.listxattr</b></dt> 
<dd>list_uaddr, path, path_uaddr, path_unquoted, size</dd> 
<dt><b>syscall.llistxattr</b></dt> 
<dd>list_uaddr, path, path_uaddr, path_unquoted, size</dd> 
<dt><b>syscall.llseek</b></dt> 
<dd>fd, offset_high, offset_low, result_uaddr, whence, whence_str</dd> 
<dt><b>syscall.lremovexattr</b></dt> 
<dd>name_str, name_str_unquoted, name_uaddr, path, path_uaddr, path_unquoted</dd> 
<dt><b>syscall.lseek</b></dt> 
<dd>fildes, offset, whence, whence_str</dd> 
<dt><b>syscall.lsetxattr</b></dt> 
<dd>flags, flags_str, name_str, name_str_unquoted, name_uaddr, path, path_uaddr, path_unquoted, size, value_str, value_uaddr</dd> 
<dt><b>syscall.lstat</b></dt> 
<dd>buf_uaddr, path, path_unquoted</dd> 
<dt><b>syscall.madvise</b></dt> 
<dd>advice, advice_str, length, start</dd> 
<dt><b>syscall.mbind</b></dt> 
<dd>flags, flags_str, len, maxnode, mode, mode_str, nmask_uaddr, start</dd> 
<dt><b>syscall.membarrier</b></dt> 
<dd>cmd, cmd_str, flags</dd> 
<dt><b>syscall.memfd_create</b></dt> 
<dd>flags, flags_str, uname, uname_unquoted</dd> 
<dt><b>syscall.memfd_secret</b></dt> 
<dd>flags, flags_str</dd> 
<dt><b>syscall.migrate_pages</b></dt> 
<dd>maxnode, new_nodes, old_nodes, pid</dd> 
<dt><b>syscall.mincore</b></dt> 
<dd>length, start, vec_uaddr</dd> 
<dt><b>syscall.mkdir</b></dt> 
<dd>mode, pathname, pathname_uaddr, pathname_unquoted</dd> 
<dt><b>syscall.mkdirat</b></dt> 
<dd>dirfd, dirfd_str, mode, pathname, pathname_unquoted</dd> 
<dt><b>syscall.mknod</b></dt> 
<dd>dev, mode, mode_str, pathname, pathname_unquoted</dd> 
<dt><b>syscall.mknodat</b></dt> 
<dd>dev, dirfd, dirfd_str, mode, mode_str, pathname, pathname_unquoted</dd> 
<dt><b>syscall.mlock</b></dt> 
<dd>addr, len</dd> 
<dt><b>syscall.mlock2</b></dt> 
<dd>addr, flags, flags_str, len</dd> 
<dt><b>syscall.mlockall</b></dt> 
<dd>flags, flags_str</dd> 
<dt><b>syscall.mmap2</b></dt> 
<dd>fd, flags, flags_str, length, pgoffset, prot, prot_str, start</dd> 
<dt><b>syscall.modify_ldt</b></dt> 
<dd>bytecount, func, ptr_uaddr</dd> 
<dt><b>syscall.mount</b></dt> 
<dd>data, data_unquoted, filesystemtype, filesystemtype_unquoted, mountflags, mountflags_str, source, source_unquoted, target, target_unquoted</dd> 
<dt><b>syscall.move_pages</b></dt> 
<dd>flags, flags_str, nodes, nr_pages, pages, pid, status</dd> 
<dt><b>syscall.mprotect</b></dt> 
<dd>addr, len, prot, prot_str</dd> 
<dt><b>syscall.mq_getsetattr</b></dt> 
<dd>mqdes, u_mqstat_uaddr, u_omqstat_uaddr</dd> 
<dt><b>syscall.mq_notify</b></dt> 
<dd>mqdes, notification_uaddr</dd> 
<dt><b>syscall.mq_open</b></dt> 
<dd>filename, filename_unquoted, mode, name_uaddr, oflag, oflag_str, u_attr_uaddr</dd> 
<dt><b>syscall.mq_timedreceive</b></dt> 
<dd>abs_timeout_uaddr, mqdes, msg_len, msg_prio_uaddr, msg_ptr_uaddr</dd> 
<dt><b>syscall.mq_timedsend</b></dt> 
<dd>abs_timeout_uaddr, mqdes, msg_len, msg_prio, msg_ptr_uaddr</dd> 
<dt><b>syscall.mq_unlink</b></dt> 
<dd>u_name, u_name_uaddr, u_name_unquoted</dd> 
<dt><b>syscall.mremap</b></dt> 
<dd>flags, flags_str, new_address, new_size, old_address, old_size</dd> 
<dt><b>syscall.msgctl</b></dt> 
<dd>buf_uaddr, cmd, cmd_str, msqid</dd> 
<dt><b>syscall.msgget</b></dt> 
<dd>key, key_str, msgflg, msgflg_str</dd> 
<dt><b>syscall.msgrcv</b></dt> 
<dd>msgflg, msgflg_str, msgp_uaddr, msgsz, msgtyp, msqid</dd> 
<dt><b>syscall.msgsnd</b></dt> 
<dd>msgflg, msgflg_str, msgp_uaddr, msgsz, msqid</dd> 
<dt><b>syscall.msync</b></dt> 
<dd>flags, flags_str, length, start</dd> 
<dt><b>syscall.munlock</b></dt> 
<dd>addr, len</dd> 
<dt><b>syscall.munlockall</b></dt> 
 
<dt><b>syscall.munmap</b></dt> 
<dd>length, start</dd> 
<dt><b>syscall.name_to_handle_at</b></dt> 
<dd>dfd, dfd_str, flags, flags_str, handle_uaddr, mnt_id_uaddr, pathname, pathname_unquoted</dd> 
<dt><b>syscall.nanosleep</b></dt> 
<dd>rem_uaddr, req_str, req_uaddr</dd> 
<dt><b>syscall.ni_syscall</b></dt> 
 
<dt><b>syscall.nice</b></dt> 
<dd>inc</dd> 
<dt><b>syscall.open</b></dt> 
<dd>filename, filename_unquoted, flags, flags_str, mode</dd> 
<dt><b>syscall.open_by_handle_at</b></dt> 
<dd>flags, flags_str, handle_uaddr, mount_dfd, mount_dfd_str</dd> 
<dt><b>syscall.openat</b></dt> 
<dd>dfd, dfd_str, filename, filename_unquoted, flags, flags_str, mode</dd> 
<dt><b>syscall.pause</b></dt> 
 
<dt><b>syscall.perf_event_open</b></dt> 
<dd>attr_uaddr, cpu, flags, flags_str, group_fd, pid</dd> 
<dt><b>syscall.personality</b></dt> 
<dd>persona</dd> 
<dt><b>syscall.pipe</b></dt> 
<dd>fildes_uaddr, flag_str, flags, pipe0, pipe1</dd> 
<dt><b>syscall.pivot_root</b></dt> 
<dd>new_root_str, new_root_str_unquoted, old_root_str, old_root_str_unquoted</dd> 
<dt><b>syscall.pkey_alloc</b></dt> 
<dd>flags, init_val, init_val_str</dd> 
<dt><b>syscall.pkey_free</b></dt> 
<dd>pkey</dd> 
<dt><b>syscall.pkey_mprotect</b></dt> 
<dd>addr, len, pkey, prot, prot_str</dd> 
<dt><b>syscall.poll</b></dt> 
<dd>nfds, timeout, ufds_uaddr</dd> 
<dt><b>syscall.ppoll</b></dt> 
<dd>fds_uaddr, nfds, sigmask, sigsetsize, tsp, tsp_str</dd> 
<dt><b>syscall.prctl</b></dt> 
<dd>arg2, arg3, arg4, arg5, option</dd> 
<dt><b>syscall.pread</b></dt> 
<dd>buf_uaddr, count, fd, offset</dd> 
<dt><b>syscall.preadv</b></dt> 
<dd>count, fd, offset, vector_uaddr</dd> 
<dt><b>syscall.preadv2</b></dt> 
<dd>count, fd, flags, flags_str, offset, vector_uaddr</dd> 
<dt><b>syscall.prlimit64</b></dt> 
<dd>new_rlim_str, new_rlim_uaddr, old_rlim_uaddr, pid, resource, resource_str</dd> 
<dt><b>syscall.process_vm_readv</b></dt> 
<dd>flags, liovcnt, local_iov_uaddr, pid, remote_iov_uaddr, riovcnt</dd> 
<dt><b>syscall.process_vm_writev</b></dt> 
<dd>flags, liovcnt, local_iov_uaddr, pid, remote_iov_uaddr, riovcnt</dd> 
<dt><b>syscall.pselect6</b></dt> 
<dd>exceptfds, nfds, readfds, sigmask, timeout, timeout_str, writefds</dd> 
<dt><b>syscall.ptrace</b></dt> 
<dd>addr, data, pid, request</dd> 
<dt><b>syscall.pwrite</b></dt> 
<dd>buf_str, buf_uaddr, count, fd, offset</dd> 
<dt><b>syscall.pwritev</b></dt> 
<dd>count, fd, offset, vector_uaddr</dd> 
<dt><b>syscall.pwritev2</b></dt> 
<dd>count, fd, flags, flags_str, offset, vector_uaddr</dd> 
<dt><b>syscall.quotactl</b></dt> 
<dd>addr_uaddr, cmd, cmd_str, id, special, special_str, special_str_unquoted</dd> 
<dt><b>syscall.read</b></dt> 
<dd>buf_uaddr, count, fd</dd> 
<dt><b>syscall.readahead</b></dt> 
<dd>count, fd, offset</dd> 
<dt><b>syscall.readdir</b></dt> 
<dd>count, dirent, fd</dd> 
<dt><b>syscall.readlink</b></dt> 
<dd>buf_uaddr, bufsiz, path, path_unquoted</dd> 
<dt><b>syscall.readlinkat</b></dt> 
<dd>buf_uaddr, bufsiz, dfd, dfd_str, path, path_unquoted</dd> 
<dt><b>syscall.readv</b></dt> 
<dd>count, fd, vector_uaddr</dd> 
<dt><b>syscall.reboot</b></dt> 
<dd>arg_uaddr, flag, flag_str, magic2, magic2_str, magic, magic_str</dd> 
<dt><b>syscall.recv</b></dt> 
<dd>buf_uaddr, flags, flags_str, len, s</dd> 
<dt><b>syscall.recvfrom</b></dt> 
<dd>addr_uaddr, addrlen_uaddr, buf_uaddr, flags, flags_str, len, s</dd> 
<dt><b>syscall.recvmmsg</b></dt> 
<dd>flags, flags_str, mmsg_uaddr, s, timeout_str, timeout_uaddr, vlen</dd> 
<dt><b>syscall.recvmsg</b></dt> 
<dd>flags, flags_str, msg_uaddr, s</dd> 
<dt><b>syscall.remap_file_pages</b></dt> 
<dd>flags, flags_str, pgoff, prot, prot_str, size, start</dd> 
<dt><b>syscall.removexattr</b></dt> 
<dd>name_str, name_str_unquoted, path, path_unquoted</dd> 
<dt><b>syscall.rename</b></dt> 
<dd>newpath, newpath_unquoted, oldpath, oldpath_unquoted</dd> 
<dt><b>syscall.renameat</b></dt> 
<dd>newdfd, newdfd_str, newname, newname_str, newname_str_unquoted, olddfd, olddfd_str, oldname, oldname_str, oldname_str_unquoted</dd> 
<dt><b>syscall.renameat2</b></dt> 
<dd>flags, flags_str, newdfd, newdfd_str, newname, newname_str, newname_str_unquoted, olddfd, olddfd_str, oldname, oldname_str, oldname_str_unquoted</dd> 
<dt><b>syscall.request_key</b></dt> 
<dd>callout_info_uaddr, description_str, description_str_unquoted, description_uaddr, destringid, type_str, type_str_unquoted, type_uaddr</dd> 
<dt><b>syscall.restart_syscall</b></dt> 
 
<dt><b>syscall.rmdir</b></dt> 
<dd>pathname, pathname_unquoted</dd> 
<dt><b>syscall.rt_sigaction</b></dt> 
<dd>act_str, act_uaddr, oact_uaddr, sig, sig_str, sigsetsize</dd> 
<dt><b>syscall.rt_sigaction32</b></dt> 
<dd>act_str, act_uaddr, oact_uaddr, sig, sig_str, sigsetsize</dd> 
<dt><b>syscall.rt_sigpending</b></dt> 
<dd>set_uaddr, sigsetsize</dd> 
<dt><b>syscall.rt_sigprocmask</b></dt> 
<dd>how, how_str, oldset_uaddr, set_str, set_uaddr, sigsetsize</dd> 
<dt><b>syscall.rt_sigqueueinfo</b></dt> 
<dd>pid, sig, sig_name, siginfo_str, uinfo_uaddr</dd> 
<dt><b>syscall.rt_sigsuspend</b></dt> 
<dd>set_str, set_uaddr, sigsetsize</dd> 
<dt><b>syscall.rt_sigtimedwait</b></dt> 
<dd>sigsetsize, uinfo_str, uinfo_uaddr, uthese_str, uthese_uaddr, uts_str, uts_uaddr</dd> 
<dt><b>syscall.rt_tgsigqueueinfo</b></dt> 
<dd>sig, sig_str, tgid, tid, uinfo_str, uinfo_uaddr</dd> 
<dt><b>syscall.sched_get_priority_max</b></dt> 
<dd>policy, policy_str</dd> 
<dt><b>syscall.sched_get_priority_min</b></dt> 
<dd>policy, policy_str</dd> 
<dt><b>syscall.sched_getaffinity</b></dt> 
<dd>len, mask_uaddr, pid</dd> 
<dt><b>syscall.sched_getattr</b></dt> 
<dd>flags, pid, sched_attr_str, sched_attr_uaddr, size</dd> 
<dt><b>syscall.sched_getparam</b></dt> 
<dd>p_uaddr, pid</dd> 
<dt><b>syscall.sched_getscheduler</b></dt> 
<dd>pid</dd> 
<dt><b>syscall.sched_rr_get_interval</b></dt> 
<dd>pid, tp_uaddr</dd> 
<dt><b>syscall.sched_setaffinity</b></dt> 
<dd>len, mask_uaddr, pid</dd> 
<dt><b>syscall.sched_setattr</b></dt> 
<dd>flags, pid, sched_attr_str, sched_attr_uaddr</dd> 
<dt><b>syscall.sched_setparam</b></dt> 
<dd>p_uaddr, pid</dd> 
<dt><b>syscall.sched_setscheduler</b></dt> 
<dd>p_uaddr, pid, policy, policy_str</dd> 
<dt><b>syscall.sched_yield</b></dt> 
 
<dt><b>syscall.seccomp</b></dt> 
<dd>flags, flags_str, op, op_str, uargs_uaddr</dd> 
<dt><b>syscall.select</b></dt> 
<dd>exceptfds_uaddr, n, readfds_uaddr, timeout_str, timeout_uaddr, writefds_uaddr</dd> 
<dt><b>syscall.semctl</b></dt> 
<dd>arg, cmd, cmdstr, semid, semnum</dd> 
<dt><b>syscall.semget</b></dt> 
<dd>key, key_str, nsems, semflg, semflg_str</dd> 
<dt><b>syscall.semop</b></dt> 
<dd>nsops, semid, sops_uaddr</dd> 
<dt><b>syscall.semtimedop</b></dt> 
<dd>nsops, semid, sops_uaddr, timeout_str, timeout_uaddr</dd> 
<dt><b>syscall.send</b></dt> 
<dd>buf, buf_uaddr, flags, flags_str, len, s</dd> 
<dt><b>syscall.sendfile</b></dt> 
<dd>count, in_fd, offset_uaddr, out_fd</dd> 
<dt><b>syscall.sendmmsg</b></dt> 
<dd>flags, flags_str, mmsg_uaddr, s, vlen</dd> 
<dt><b>syscall.sendmsg</b></dt> 
<dd>flags, flags_str, msg_uaddr, s</dd> 
<dt><b>syscall.sendto</b></dt> 
<dd>buf, buf_uaddr, flags, flags_str, len, s, to_str, to_uaddr, tolen</dd> 
<dt><b>syscall.set_mempolicy</b></dt> 
<dd>maxnode, mode, mode_str, nmask_uaddr</dd> 
<dt><b>syscall.set_robust_list</b></dt> 
<dd>len, list_head_uaddr</dd> 
<dt><b>syscall.set_thread_area</b></dt> 
<dd>u_info_str, u_info_uaddr</dd> 
<dt><b>syscall.set_tid_address</b></dt> 
<dd>tidptr_uaddr</dd> 
<dt><b>syscall.setdomainname</b></dt> 
<dd>domainname_str, domainname_str_unquoted, domainname_uaddr, len</dd> 
<dt><b>syscall.setfsgid</b></dt> 
<dd>fsgid</dd> 
<dt><b>syscall.setfsuid</b></dt> 
<dd>fsuid</dd> 
<dt><b>syscall.setgid</b></dt> 
<dd>gid</dd> 
<dt><b>syscall.setgroups</b></dt> 
<dd>list_uaddr, size</dd> 
<dt><b>syscall.sethostname</b></dt> 
<dd>hostname_uaddr, len, name_str, name_str_unquoted</dd> 
<dt><b>syscall.setitimer</b></dt> 
<dd>ovalue_uaddr, value_str, value_uaddr, which, which_str</dd> 
<dt><b>syscall.setns</b></dt> 
<dd>fd, nstype, nstype_str</dd> 
<dt><b>syscall.setpgid</b></dt> 
<dd>pgid, pid</dd> 
<dt><b>syscall.setpriority</b></dt> 
<dd>prio, which, which_str, who</dd> 
<dt><b>syscall.setregid</b></dt> 
<dd>egid, rgid</dd> 
<dt><b>syscall.setregid16</b></dt> 
<dd>egid, rgid</dd> 
<dt><b>syscall.setresgid</b></dt> 
<dd>egid, rgid, sgid</dd> 
<dt><b>syscall.setresgid16</b></dt> 
<dd>egid, rgid, sgid</dd> 
<dt><b>syscall.setresuid</b></dt> 
<dd>euid, ruid, suid</dd> 
<dt><b>syscall.setresuid16</b></dt> 
<dd>euid, ruid, suid</dd> 
<dt><b>syscall.setreuid</b></dt> 
<dd>euid, ruid</dd> 
<dt><b>syscall.setreuid16</b></dt> 
<dd>euid, ruid</dd> 
<dt><b>syscall.setrlimit</b></dt> 
<dd>resource, resource_str, rlim_str, rlim_uaddr</dd> 
<dt><b>syscall.setsid</b></dt> 
 
<dt><b>syscall.setsockopt</b></dt> 
<dd>fd, level, level_str, optlen, optname, optname_str, optval_uaddr</dd> 
<dt><b>syscall.settimeofday</b></dt> 
<dd>tv_str, tv_uaddr, tz_str, tz_uaddr</dd> 
<dt><b>syscall.settimeofday32</b></dt> 
<dd>tv_str, tv_uaddr, tz_str, tz_uaddr</dd> 
<dt><b>syscall.setuid</b></dt> 
<dd>uid</dd> 
<dt><b>syscall.setxattr</b></dt> 
<dd>flags, flags_str, name_str, name_str_unquoted, name_uaddr, path, path_uaddr, path_unquoted, size, value_str, value_uaddr</dd> 
<dt><b>syscall.sgetmask</b></dt> 
 
<dt><b>syscall.shmat</b></dt> 
<dd>shmaddr_uaddr, shmflg, shmflg_str, shmid</dd> 
<dt><b>syscall.shmctl</b></dt> 
<dd>buf_uaddr, cmd, cmd_str, shmid</dd> 
<dt><b>syscall.shmdt</b></dt> 
<dd>shmaddr_uaddr</dd> 
<dt><b>syscall.shmget</b></dt> 
<dd>key, shmflg, shmflg_str, size</dd> 
<dt><b>syscall.shutdown</b></dt> 
<dd>how, how_str, s</dd> 
<dt><b>syscall.sigaction32</b></dt> 
<dd>act_str, act_uaddr, oact_uaddr, sig, sig_str</dd> 
<dt><b>syscall.sigaltstack</b></dt> 
<dd>uoss_uaddr, uss_str, uss_uaddr</dd> 
<dt><b>syscall.signal</b></dt> 
<dd>handler, handler_str, sig, sig_str</dd> 
<dt><b>syscall.signalfd</b></dt> 
<dd>flags</dd> 
<dt><b>syscall.sigpending</b></dt> 
<dd>set</dd> 
<dt><b>syscall.sigprocmask</b></dt> 
<dd>how, how_str, oldset_uaddr, set_uaddr</dd> 
<dt><b>syscall.sigsuspend</b></dt> 
<dd>mask, mask_str</dd> 
<dt><b>syscall.socket</b></dt> 
<dd>family, family_str, protocol, protocol_str, type, type_str</dd> 
<dt><b>syscall.socketpair</b></dt> 
<dd>family, family_str, protocol, protocol_str, sv_uaddr, type, type_str</dd> 
<dt><b>syscall.splice</b></dt> 
<dd>fd_in, fd_out, flags, flags_str, len, off_in, off_out</dd> 
<dt><b>syscall.ssetmask</b></dt> 
<dd>newmask, newmask_str</dd> 
<dt><b>syscall.stat</b></dt> 
<dd>buf_uaddr, filename, filename_uaddr, filename_unquoted</dd> 
<dt><b>syscall.statfs</b></dt> 
<dd>buf_uaddr, path, path_unquoted</dd> 
<dt><b>syscall.statfs64</b></dt> 
<dd>buf_uaddr, path, path_unquoted, sz</dd> 
<dt><b>syscall.statx</b></dt> 
<dd>buf_uaddr, dfd, dfd_str, filename, filename_uaddr, filename_unquoted, flags, flags_str, mask, mask_str</dd> 
<dt><b>syscall.stime</b></dt> 
<dd>t_uaddr</dd> 
<dt><b>syscall.swapoff</b></dt> 
<dd>path, path_uaddr, path_unquoted</dd> 
<dt><b>syscall.swapon</b></dt> 
<dd>path, path_uaddr, path_unquoted, swapflags, swapflags_str</dd> 
<dt><b>syscall.symlink</b></dt> 
<dd>newpath, oldpath, oldpath_unquoted</dd> 
<dt><b>syscall.symlinkat</b></dt> 
<dd>newdfd, newdfd_str, newname, newname_str, newname_str_unquoted, oldname, oldname_str, oldname_str_unquoted</dd> 
<dt><b>syscall.sync</b></dt> 
 
<dt><b>syscall.sync_file_range</b></dt> 
<dd>fd, flags, flags_str, nbytes, offset</dd> 
<dt><b>syscall.syncfs</b></dt> 
<dd>fd</dd> 
<dt><b>syscall.sysfs</b></dt> 
<dd>arg1, arg2, option</dd> 
<dt><b>syscall.sysinfo</b></dt> 
<dd>info_str, info_uaddr</dd> 
<dt><b>syscall.syslog</b></dt> 
<dd>bufp_uaddr, len, type</dd> 
<dt><b>syscall.tee</b></dt> 
<dd>fdin, fdout, flags, len</dd> 
<dt><b>syscall.tgkill</b></dt> 
<dd>pid, sig, sig_str, tgid</dd> 
<dt><b>syscall.time</b></dt> 
<dd>t_uaddr</dd> 
<dt><b>syscall.timer_create</b></dt> 
<dd>clockid, clockid_str, evp_uaddr, timerid_uaddr</dd> 
<dt><b>syscall.timer_delete</b></dt> 
<dd>timerid</dd> 
<dt><b>syscall.timer_getoverrun</b></dt> 
<dd>timerid</dd> 
<dt><b>syscall.timer_gettime</b></dt> 
<dd>timerid, value_uaddr</dd> 
<dt><b>syscall.timer_settime</b></dt> 
<dd>flags, ovalue_uaddr, timerid, value_str, value_uaddr</dd> 
<dt><b>syscall.timerfd_create</b></dt> 
<dd>clockid, clockid_str, flags, flags_str</dd> 
<dt><b>syscall.timerfd_gettime</b></dt> 
<dd>fd, value_uaddr</dd> 
<dt><b>syscall.timerfd_settime</b></dt> 
<dd>fd, flags, flags_str, ovalue_uaddr, value_str, value_uaddr</dd> 
<dt><b>syscall.times</b></dt> 
<dd>buf_str, buf_uaddr</dd> 
<dt><b>syscall.tkill</b></dt> 
<dd>pid, sig, sig_str</dd> 
<dt><b>syscall.truncate</b></dt> 
<dd>length, path, path_uaddr, path_unquoted</dd> 
<dt><b>syscall.umask</b></dt> 
<dd>mask</dd> 
<dt><b>syscall.umount</b></dt> 
<dd>flags, flags_str, target, target_unquoted</dd> 
<dt><b>syscall.uname</b></dt> 
<dd>name_uaddr</dd> 
<dt><b>syscall.unlink</b></dt> 
<dd>pathname, pathname_uaddr, pathname_unquoted</dd> 
<dt><b>syscall.unlinkat</b></dt> 
<dd>dfd, dfd_str, flag, flag_str, pathname, pathname_str, pathname_str_unquoted</dd> 
<dt><b>syscall.unshare</b></dt> 
<dd>unshare_flags, unshare_flags_str</dd> 
<dt><b>syscall.userfaultfd</b></dt> 
<dd>flags, flags_str</dd> 
<dt><b>syscall.ustat</b></dt> 
<dd>dev, ubuf_uaddr</dd> 
<dt><b>syscall.ustat32</b></dt> 
<dd>dev, ubuf_uaddr</dd> 
<dt><b>syscall.utime</b></dt> 
<dd>actime, buf_uaddr, filename, filename_uaddr, filename_unquoted, modtime</dd> 
<dt><b>syscall.utimensat</b></dt> 
<dd>dfd, dfd_str, filename, filename_uaddr, filename_unquoted, flags, flags_str, tsp_str, tsp_uaddr</dd> 
<dt><b>syscall.utimes</b></dt> 
<dd>filename, filename_uaddr, filename_unquoted, tvp_uaddr, tvp_uaddr_str</dd> 
<dt><b>syscall.vfork</b></dt> 
 
<dt><b>syscall.vhangup</b></dt> 
 
<dt><b>syscall.vmsplice</b></dt> 
<dd>fd, flags, flags_str, iov, nr_segs</dd> 
<dt><b>syscall.wait4</b></dt> 
<dd>options, options_str, pid, rusage_uaddr, status_uaddr</dd> 
<dt><b>syscall.waitid</b></dt> 
<dd>infop_uaddr, options, options_str, pid, rusage_uaddr, which, which_str</dd> 
<dt><b>syscall.waitpid</b></dt> 
<dd>options, options_str, pid, status_uaddr</dd> 
<dt><b>syscall.write</b></dt> 
<dd>buf_str, buf_uaddr, count, fd</dd> 
<dt><b>syscall.writev</b></dt> 
<dd>count, fd, vector_uaddr  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
