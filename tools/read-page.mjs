#!/usr/bin/env node
// 用法: node read_page_pw.mjs <URL> [截图路径]
// 用 Playwright 渲染 JS 动态页面，输出页面可见文本（可选截图）
import { chromium } from 'playwright';
const url = process.argv[2];
const shot = process.argv[3];
if (!url) {
  console.error('用法: node read_page_pw.mjs <URL> [截图路径]');
  process.exit(1);
}
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage();
try {
  await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
  await page.waitForTimeout(2500);
  const text = await page.evaluate(() => document.body.innerText);
  console.log(text.trim() || '(页面无可见文本，可能是 canvas 渲染或需要登录)');
  if (shot) {
    await page.screenshot({ path: shot, fullPage: true });
    console.log(`\n[截图已保存] ${shot}`);
  }
} catch (e) {
  console.error('读取失败:', e.message);
} finally {
  await browser.close();
}
