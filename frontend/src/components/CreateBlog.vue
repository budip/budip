<template>
  <section class="page-shell">
    <header class="page-heading"><h1 class="page-title">New post</h1></header>
    <form class="panel editor-form" @submit.prevent="submitPost">
      <div>
        <label for="title">Title</label>
        <input id="title" v-model="title" class="field" type="text" required />
      </div>
      <div>
        <label for="content">Content</label>
        <textarea id="content" v-model="content" class="field" rows="14" placeholder="Markdown is supported." required />
      </div>
      <div class="form-actions">
        <button type="submit" class="lab-button">Publish</button>
        <button type="button" class="lab-button secondary" @click="cancelPost">Cancel</button>
      </div>
    </form>
    <p v-if="successMessage" role="status">{{ successMessage }} <RouterLink to="/blog">View all posts</RouterLink></p>
  </section>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const title = ref('');
const content = ref('');
const successMessage = ref(null);
const router = useRouter();

const submitPost = async () => {
    try {
        const response = await fetch('/api/posts/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title: title.value, content: content.value })
        });

        if (response.ok) {
            successMessage.value = "Blog post created!";
            title.value = '';
            content.value = '';
            setTimeout(() => router.push('/blog'), 2000);
        } else {
            throw new Error('Failed to create post');
        }
    } catch (error) {
        console.error("Error creating blog post:", error);
    }
};

const cancelPost = () => {
    router.push('/blog');
};
</script>
